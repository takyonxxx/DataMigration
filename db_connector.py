import concurrent
import concurrent.futures
import logging
from abc import abstractmethod, ABCMeta
from concurrent.futures import as_completed
import multiprocessing.pool
import functools
import psycopg2
import psycopg2.extras
from sqlalchemy import create_engine, MetaData, Table

from maps import migration_map

logger = logging.getLogger(__name__)


def timeout(max_timeout):
    """Timeout decorator, parameter in seconds."""

    def timeout_decorator(item):
        """Wrap the original function."""

        @functools.wraps(item)
        def func_wrapper(*args, **kwargs):
            """Closure for function."""
            pool = multiprocessing.pool.ThreadPool(processes=1)
            async_result = pool.apply_async(item, args, kwargs)
            # raises a TimeoutError if execution exceeds max_timeout
            return async_result.get(max_timeout)

        return func_wrapper

    return timeout_decorator


class DBConnector(metaclass=ABCMeta):
    _instance = None

    def __new__(cls, _from, _to):
        if cls._instance is None:
            cls._instance = super(DBConnector, cls).__new__(cls)
        return cls._instance

    @abstractmethod
    def connect_from(self): pass

    @abstractmethod
    def disconnect_from(self): pass

    @abstractmethod
    def connect_to(self): pass

    @abstractmethod
    def disconnect_to(self): pass


class PostgresSQLCon(DBConnector):
    def __init__(self, _from, _to):

        self.from_conn = None
        self.to_conn = None

        self.from_uri = _from.get("uri", "")
        self.from_db_name = _from.get("db_name", "")
        self.from_db_schema = _from.get("db_schema", "")
        self.from_username = _from.get("username", "")
        self.from_password = _from.get("password", "")
        self.from_port = _from.get("port", 5432)
        self.from_connected = False

        self.to_uri = _to.get("uri", "")
        self.to_db_name = _to.get("db_name", "")
        self.to_db_schema = _to.get("db_schema", "")
        self.to_username = _to.get("username", "")
        self.to_password = _to.get("password", "")
        self.to_port = _to.get("port", 5432)
        self.to_connected = False

    @timeout(5.0)
    def connect_from(self):
        print(self.from_db_name, self.from_username, self.from_password, self.from_uri, self.from_port)
        try:
            with psycopg2.connect(dbname=self.from_db_name,
                                  user=self.from_username,
                                  password=self.from_password,
                                  host=self.from_uri,
                                  port=self.from_port) as conn:
                if conn:
                    self.from_conn = conn
                    self.from_connected = True
                    print(f'Connected to: {self.from_uri}:{self.from_port}/{self.from_db_name}/{self.from_db_schema}')
        except Exception as err:
            print(err)
            print(f'Unable to connect to: {self.from_uri}:{self.from_port}/{self.from_db_name}/{self.from_db_schema}')

        return self.from_conn

    def disconnect_from(self):
        if self.from_conn:
            self.from_conn.close()
            self.from_conn = None
            self.from_connected = False
            print('Disconnected from the source database')

    def get_tables_from(self):
        if self.is_connected_from():
            cursor = self.from_conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            schemas = self.from_db_schema.split(",")
            schemas = ', '.join(f"'{w}'" for w in schemas).replace(" ", "")
            cursor.execute(f"SELECT table_schema, table_name FROM information_schema.tables "
                           f"WHERE table_schema IN ({schemas}) ORDER BY table_schema, table_name")
            tables = cursor.fetchall()
            cursor.close()
            return tables
        return None

    def get_tree_from(self):
        tree = self.get_tables_from()
        return tree

    def is_connected_from(self):
        return self.from_connected

    @timeout(5.0)
    def connect_to(self):
        try:
            with psycopg2.connect(dbname=self.to_db_name,
                                  user=self.to_username,
                                  password=self.to_password,
                                  host=self.to_uri,
                                  port=self.to_port) as conn:
                if conn:
                    self.to_conn = conn
                    self.to_connected = True
                    print(f'Connected to: {self.to_uri}:{self.to_port}/{self.to_db_name}/{self.to_db_schema}')
        except Exception as err:
            print(err)
            print(f'Unable to connect to: {self.to_uri}:{self.to_port}/{self.to_db_name}/{self.to_db_schema}')

        return self.to_conn

    def disconnect_to(self):
        if self.to_conn:
            self.to_conn.close()
            self.to_conn = None
            self.to_connected = False
            print('Disconnected from the destination database')

    def get_tables_to(self):
        if self.is_connected_to():
            cursor = self.to_conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            schemas = self.to_db_schema.split(",")
            schemas = ', '.join(f"'{w}'" for w in schemas).replace(" ", "")
            cursor.execute(f"SELECT table_schema, table_name FROM information_schema.tables "
                           f"WHERE table_schema IN ({schemas}) ORDER BY table_schema, table_name")
            tables = cursor.fetchall()
            cursor.close()
            return tables
        return None

    def get_tree_to(self):
        tree = self.get_tables_to()
        return tree

    def is_connected_to(self):
        return self.to_connected

    def migrate(self):
        print("Processing {}.{}".format(self.from_db_name, self.from_db_schema))
        tree_from = self.get_tree_from()

        for table in tree_from:
            with self.from_conn.cursor() as cursor:
                if table['table_name'] not in migration_map:
                    continue
                try:
                    source_table_desc = '{}.{}'.format(table['table_schema'], table['table_name'])
                    target_table_name = migration_map[table['table_name']]
                    target_table_desc = '{}.{}'.format(self.to_db_schema, target_table_name)

                    print(f"Copying data from {source_table_desc} to {target_table_desc}")

                    # Get common columns between source and target tables
                    cursor.execute(f"SELECT column_name FROM information_schema.columns "
                                   f"WHERE table_schema = '{table['table_schema']}' "
                                   f"AND table_name = '{table['table_name']}'")
                    source_columns = [row[0] for row in cursor.fetchall()]

                    cursor.execute(f"SELECT column_name FROM information_schema.columns "
                                   f"WHERE table_schema = '{self.to_db_schema}' "
                                   f"AND table_name = '{target_table_name}'")
                    target_columns = [row[0] for row in cursor.fetchall()]

                    common_columns = set(source_columns).intersection(target_columns)

                    # Fetch data from source table and insert into target table
                    cursor.execute(f"SELECT {', '.join(common_columns)} FROM {source_table_desc}")
                    rows = cursor.fetchall()
                    for row in rows:
                        print(row)
                        # placeholders = ', '.join(['%s'] * len(common_columns))
                        # insert_query = (f"INSERT INTO {target_table_desc} ({', '.join(common_columns)}) "
                        #                 f"VALUES ({placeholders})")
                        # with self.to_conn.cursor() as target_cursor:
                        #     target_cursor.execute(insert_query, row)

                    self.to_conn.commit()

                except Exception as err:
                    print("process_tables: {}".format(err))
                    self.from_conn.rollback()  # due to 'current transaction is aborted' error

        print("Migration completed.")

    def migrate_async(self):
        def make_request():
            return self.migrate()

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future = executor.submit(make_request)
            for completed_future in as_completed([future]):
                return_value = completed_future.result()
                return return_value

    def migrate_tables(self):
        if not self.to_conn:
            self.connect_to()
        if not self.from_conn:
            self.connect_from()

        if self.from_conn and self.to_conn:
            self.migrate_async()
#
# for table in tree_from:
#     table_source_name = table['table_name']
#     table_target_name = migration_map[table['table_name']]
#
#     # Create SQLAlchemy engine instances
#     engine_source = create_engine(self.from_conn)
#     engine_target = create_engine(self.to_conn)
#
#     # Reflect tables from the databases
#     metadata_source = MetaData()
#     metadata_source.reflect(bind=engine_source, schema=self.from_db_schema, only=[table_source_name])
#     table_source = Table(table_source_name, metadata_source, autoload=True, autoload_with=engine_source)
#
#     metadata_target = MetaData()
#     metadata_target.reflect(bind=engine_target, schema=self.to_db_schema, only=[table_target_name])
#     table_target = Table(table_target_name, metadata_target, autoload=True, autoload_with=engine_target)
#
#     # Check if table_target is a valid SQLAlchemy Table object
#     if not isinstance(table_target, Table):
#         print("table_target is not a valid SQLAlchemy Table object.")
#         continue  # Skip to the next table in case of an invalid table_target
#
#     # Retrieve column names from the source table
#     columns_to_copy = list(table_source.columns.keys()) if isinstance(table_source, Table) else []
#
#     # Retrieve column names from the target table
#     columns_to_match = list(table_target.columns.keys())
#
#     # Filter column names from table_target that are also present in columns_to_copy
#     columns_to_match = [column_name for column_name in columns_to_match if column_name in columns_to_copy]
#
#     # Build and execute SQL statement to copy data
#     # Assuming there's a column named 'user_id' in both tables
#     query = table_source.select().where(table_source.c.user_id == table_target.c.user_id)
#
#     insert_query = table_target.insert().from_select(columns_to_match, query)
#
#     with engine_target.connect() as conn2:
#         result = conn2.execute(insert_query)
#         print(f"{result.rowcount} rows inserted into {table_target_name} table.")
