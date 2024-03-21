import concurrent
import concurrent.futures
import logging
from abc import abstractmethod, ABCMeta
from concurrent.futures import as_completed
import multiprocessing.pool
import functools
import psycopg2
import psycopg2.extras
# from sqlalchemy import create_engine, MetaData, Table

from maps import migration_map, via_process_map, via_process_detail_map, via_transaction_map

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

        try:
            # Loop through tables in the tree
            for table in ['via_process', 'via_process_detail', 'via_transaction']:
                if table not in migration_map:
                    continue

                # Get source and target table descriptions
                source_table_desc = '{}.{}'.format(self.from_db_schema, table)
                target_table_name = migration_map[table]
                target_table_desc = '{}.{}'.format(self.to_db_schema, target_table_name)

                column_map = None
                if table == 'via_process':
                    column_map = via_process_map
                elif table == 'via_process_detail':
                    column_map = via_process_detail_map
                elif table == 'via_transaction':
                    column_map = via_transaction_map
                if column_map is None:
                    continue

                # Construct the column list for the SELECT query
                column_list = []
                for source_column, target_column in column_map.items():
                    # Handle renamed keys for created_date and updated_date
                    if source_column == 'operation_date_created':
                        column_list.append(f"operation_date AS {target_column}")
                    elif source_column == 'operation_date_updated':
                        column_list.append(f"operation_date AS {target_column}")
                    elif source_column == 'request_id':
                        with self.from_conn.cursor() as cursor:
                            cursor.execute(f"SELECT request_id FROM {source_table_desc}")
                            request_ids = cursor.fetchall()
                            print(len(request_ids))
                            # for request_id in request_ids:
                            #     print(request_id[0])
                        column_list.append(f"request_id AS {target_column}")
                    else:
                        # Check if the source column exists
                        with self.from_conn.cursor() as cursor:
                            cursor.execute(f"SELECT column_name FROM information_schema.columns "
                                           f"WHERE table_schema = '{self.from_db_schema}' "
                                           f"AND table_name = '{table}' "
                                           f"AND column_name = '{source_column}'")
                            if cursor.fetchone() is None:
                                print(f"Column '{source_column}' not found in source table '{table}'.")
                                continue
                        column_list.append(f"{source_column} AS {target_column}")

                # Construct the SQL query to copy data
                sql_query = f"INSERT INTO {target_table_desc} SELECT {', '.join(column_list)} FROM {source_table_desc}"

            #     # Execute the SQL query
            #     with self.from_conn.cursor() as cursor:
            #         cursor.execute(sql_query)
            #
            # # Commit the transaction
            # self.to_conn.commit()

        except Exception as err:
            print("Error during migration: {}".format(err))
            self.to_conn.rollback()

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

