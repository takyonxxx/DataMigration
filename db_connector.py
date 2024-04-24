import concurrent
import concurrent.futures
import json
import logging
from abc import abstractmethod, ABCMeta
from concurrent.futures import as_completed
from datetime import datetime
import multiprocessing.pool
import functools
import psycopg2
import psycopg2.extras
import requests
from psycopg2.extras import execute_values

from maps import migration_map, via_process_map, via_process_detail_map, via_transaction_map, \
    via_process_request_status_map, tbl_stage, tbl_status, form_ids
from tables_source import verificationType, tbl_consent_type_choices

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
        self.to_conn = None
        self.to_connected = False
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
            print("")
            # Loop through tables in the migration_map
            for table in migration_map:
                # Get source and target table descriptions
                source_table_desc = '{}.{}'.format(self.from_db_schema, table)
                target_table_name = migration_map[table]
                target_table_desc = '{}.{}'.format(self.to_db_schema, target_table_name)
                via_process_table = '{}.{}'.format(self.from_db_schema, 'via_process')
                via_process_detail_table = '{}.{}'.format(self.from_db_schema, 'via_process_detail')
                table_request = '{}.{}'.format(self.to_db_schema, "tbl_request")

                column_map = None
                _ids = []
                if table == 'via_process':
                    column_map = via_process_map
                elif table == 'via_process_detail':
                    column_map = via_process_detail_map
                elif table == 'via_transaction':
                    column_map = via_transaction_map

                if column_map is None:
                    continue

                _all_db_values = []
                with self.from_conn.cursor() as cursor:
                    if table == 'via_process_detail':
                        # cursor.execute(f"""
                        #     SELECT
                        #         vpd.*,  -- All fields from via_process_detail_table
                        #         vp.*    -- All fields from via_process_table
                        #     FROM via_original.iys.via_process_detail vpd
                        #     JOIN via_original.iys.via_process vp ON vpd.via_process_id = vp.id
                        #     where consent_cm = true and consent_pd = false
                        # """)
                        # cursor.execute(f"""
                        #     SELECT
                        #         vpd.*,  -- All fields from via_process_detail_table
                        #         vp.*    -- All fields from via_process_table
                        #     FROM via_original.iys.via_process_detail vpd
                        #     JOIN via_original.iys.via_process vp ON vpd.via_process_id = vp.id
                        #     where consent_cm = false and consent_pd = true
                        # """)
                        cursor.execute(f"""
                            SELECT
                                vpd.*,  -- All fields from via_process_detail_table
                                vp.*    -- All fields from via_process_table
                            FROM via_original.iys.via_process_detail vpd
                            JOIN via_original.iys.via_process vp ON vpd.via_process_id = vp.id
                            where consent_cm = true and consent_pd = true
                        """)
                    elif table == 'via_transaction':
                        # Query to select rows where via_process_request_id does not contain an underscore
                        query_no_underscore = f"""
                            SELECT *, NULL AS left_side 
                            FROM {source_table_desc}
                            WHERE via_process_request_id IS NOT NULL 
                            AND POSITION('_' IN via_process_request_id) = 0
                        """

                        # Query to select rows where via_process_request_id contains an underscore
                        query_with_underscore = f"""
                            SELECT *, SPLIT_PART(via_process_request_id, '_', 1) AS left_side 
                            FROM {source_table_desc}
                            WHERE via_process_request_id IS NOT NULL 
                            AND POSITION('_' IN via_process_request_id) > 0
                        """

                        # Combine the results of both queries
                        final_query = f"{query_no_underscore} UNION ALL {query_with_underscore}"

                        # Execute the final query
                        cursor.execute(final_query)
                    else:
                        cursor.execute(f"SELECT * FROM {source_table_desc}")

                    print(f"Calculating values of {table}")
                    rows = cursor.fetchall()
                    print(f"Get values of {table} length : ", len(rows))

                    column_names = [desc[0] for desc in cursor.description]

                    if table == 'via_transaction':
                        via_process_ids = {}
                        via_process_request_ids = set()

                        for row in rows:
                            if 'via_process_request_id' in column_map:
                                via_process_request_ids.add(row[column_names.index('via_process_request_id')])

                        via_process_request_ids = list(via_process_request_ids)  # Convert set to list for slicing
                        chunk_size = 1000

                        # Split via_process_request_ids into chunks
                        chunks = [via_process_request_ids[i:i + chunk_size] for i in
                                  range(0, len(via_process_request_ids), chunk_size)]

                        # Fetch via_process_id values in chunks
                        for chunk in chunks:
                            try:
                                with self.from_conn.cursor() as sub_cursor:
                                    sub_cursor.execute(
                                        f"SELECT request_id, id FROM {via_process_table} WHERE request_id IN %s",
                                        (tuple(chunk),))
                                    for request_id, via_process_id in sub_cursor:
                                        # try:
                                        #     with self.to_conn.cursor() as sub_cursor_req:
                                        #         sub_cursor_req.execute(
                                        #             f"SELECT 1 FROM {table_request} WHERE id = %s",
                                        #             (via_process_id,)
                                        #         )
                                        #         exists = sub_cursor_req.fetchone() is not None
                                        # except psycopg2.Error as e:
                                        #     exists = False
                                        #
                                        # # If the request_id value doesn't exist, set it to a default value of 1
                                        # if not exists:
                                        #     via_process_id = 1

                                        via_process_ids[request_id] = via_process_id
                            except psycopg2.Error as e:
                                # Handle psycopg2 errors
                                if isinstance(e, psycopg2.OperationalError) and 'SSL SYSCALL' in str(e):
                                    print("SSL SYSCALL error occurred during database query.")
                                    # Optionally, you can retry the database query or perform other actions
                                else:
                                    print(f"Error fetching data from database: {e}")

                    count = 0
                    print(f"Preparing values of {table} length : ", len(rows))
                    for row in rows:
                        row_json = {}
                        properties_json = {}
                        count += 1
                        for column_name, value in zip(column_names, row):
                            if column_name in column_map:
                                if table == 'via_process':
                                    if column_name == "iys_code":
                                        if value:
                                            row_json['iys_code'] = str(value)
                                            for form_id in form_ids:
                                                if form_id["iys_code"] == str(value):
                                                    row_json['form_id'] = str(form_id["id"])
                                                    break
                                        else:
                                            row_json['form_id'] = ""
                                            row_json['iys_code'] = ""

                                    elif column_name == "verification_type":
                                        verification_type_value = None
                                        for verification_type_title, verification_type_info in verificationType.items():
                                            if verification_type_info["title"] == value:
                                                verification_type_value = verification_type_info["id"]
                                                break
                                        if not verification_type_value:
                                            verification_type_value = 10
                                        row_json['source_id'] = verification_type_value
                                    else:
                                        row_json[column_map[column_name]] = value
                                elif table == 'via_process_detail':
                                    if column_name == "operation_status":
                                        operation_status = False
                                        properties_json["status"] = value
                                        if value == 'ONAY':
                                            operation_status = True
                                        row_json['operation_status'] = operation_status
                                    elif column_name == "type":
                                        properties_json["type"] = value
                                        for operation_type_title, operation_type_info in tbl_consent_type_choices.items():
                                            if operation_type_info["title"] == value:
                                                operation_type = operation_type_info["id"]
                                                row_json['type_id'] = operation_type
                                                break
                                            else:
                                                row_json['type_id'] = 7
                                    elif column_name == "operation_date":
                                        row_json['creation_date'] = value
                                        row_json['updated_date'] = value
                                    elif column_name == "title":
                                        properties_json["title"] = value
                                    elif column_name == "user_id":
                                        properties_json["userId"] = value
                                    elif column_name == "user_ip":
                                        properties_json["userIp"] = value
                                    elif column_name == "user_id":
                                        properties_json["userId"] = value
                                    elif column_name == "user_type":
                                        properties_json["userType"] = value
                                    elif column_name == "short_url":
                                        properties_json["shortUrl"] = value
                                    elif column_name == "recipient":
                                        properties_json["recipient"] = value
                                    elif column_name == "request_id":
                                        properties_json["requestId"] = value
                                    elif column_name == "brand_codes":
                                        properties_json["brandCodes"] = value
                                    elif column_name == "base_doc_link":
                                        properties_json["documentLink"] = value
                                    elif column_name == "base_doc_id":
                                        properties_json["documentId"] = value
                                    elif column_name == "base_doc_id":
                                        properties_json["documentId"] = value
                                    elif column_name == "approval_url":
                                        properties_json["approvalUrl"] = value
                                    elif column_name == "approving_user_ip":
                                        properties_json["approvingIp"] = value
                                    elif column_name == "consent_date":
                                        if value:
                                            properties_json["consentDate"] = str(value)
                                        else:
                                            properties_json["consentDate"] = None
                                    elif column_name == "otp_code_retry_count":
                                        properties_json["otpRetryCount"] = value
                                    elif column_name == "otp_code_request_time":
                                        if value:
                                            properties_json["otpCodeRequestTime"] = str(value)
                                        else:
                                            properties_json["otpCodeRequestTime"] = None
                                    elif column_name == "recipient_name":
                                        properties_json["recipientName"] = value
                                    elif column_name == "recipient_type":
                                        properties_json["recipientType"] = value
                                    elif column_name == "recipient_type":
                                        properties_json["recipientType"] = value
                                    elif column_name == "service_provider_short_name":
                                        properties_json["serviceProviderShortName"] = value
                                    elif column_name == "otp_id":
                                        # notificationResponseOidList = {
                                        #     "etkOid": value,
                                        #     "kvkOid": None
                                        # }
                                        # notificationResponseOidList = {
                                        #     "etkOid": None,
                                        #     "kvkOid": value
                                        # }
                                        notificationResponseOidList = None
                                        properties_json["notificationResponseOidList"] = \
                                            notificationResponseOidList
                                    elif column_name == "response_otp_code":
                                        # notificationResponseOtpCodeList = {
                                        #     "etkResponseOtpCode": value,
                                        #     "kvkResponseOtpCode": None
                                        # }
                                        # notificationResponseOtpCodeList = {
                                        #     "etkResponseOtpCode": None,
                                        #     "kvkResponseOtpCode": value
                                        # }
                                        notificationResponseOtpCodeList = None
                                        properties_json["notificationResponseOtpCodeList"] = \
                                            notificationResponseOtpCodeList
                                    else:
                                        row_json[column_map[column_name]] = value
                                elif table == 'via_transaction':
                                    if column_name == "transaction_type":
                                        if value == 0:
                                            transaction_type = "TOP_UP"
                                        else:
                                            transaction_type = "EXPENDITURE"
                                        row_json['transaction_type'] = transaction_type
                                    elif column_name == 'via_process_request_id':
                                        request_id_value = via_process_ids.get(value, 1)
                                        row_json['request_id'] = int(request_id_value)
                                    else:
                                        row_json[column_map[column_name]] = value

                        if table == 'via_process_detail':
                            properties_json = json.dumps(properties_json)
                            row_json["properties"] = properties_json

                        _all_db_values.append(row_json)

                # print(_all_db_values[:10])

                print(f"inserting values of {table} length : ", len(_all_db_values))
                data = [tuple(row.get(column, '') for column in _all_db_values[0].keys()) for row in _all_db_values]
                columns = ', '.join(_all_db_values[0].keys())
                insert_query = f"INSERT INTO {target_table_desc} ({columns}) VALUES %s ON CONFLICT (id) DO NOTHING "

                with self.to_conn.cursor() as cursor:
                    try:
                        execute_values(cursor, insert_query, data, page_size=1000)  # Adjust page_size as needed
                        self.to_conn.commit()  # Commit the transaction
                        print(f"Inserted {len(data)} rows into {target_table_desc}")
                    except psycopg2.Error as e:
                        self.to_conn.rollback()  # Rollback in case of error
                        print(f"Error inserting into {target_table_desc}: {e}")

        except Exception as err:
            print("Error during migration: {}".format(err))
            self.to_conn.rollback()

        print("Migration completed.")

    def create_history(self):
        via_process_table = '{}.{}'.format(self.from_db_schema, 'via_process')
        via_process_detail_table = '{}.{}'.format(self.from_db_schema, 'via_process_detail')
        tbl_request_history_table = '{}.{}'.format(self.to_db_schema, 'tbl_request_history')
        table_request_detail = '{}.{}'.format(self.to_db_schema, "tbl_request_detail")
        with self.from_conn.cursor() as cursor:
            cursor.execute(f"""
                SELECT 
                    vp.id as via_process_id,
                    vpd.id as detail_id,
                    vpd.operation_date as creation_date,
                    vp.request_status
                FROM {via_process_detail_table} vpd
                JOIN {via_process_table} vp ON vpd.via_process_id = vp.id
            """)
            rows = cursor.fetchall()
            column_names = [desc[0] for desc in cursor.description]
            _all_db_values = []

            for row in rows:
                row_json = {}
                for column_name, value in zip(column_names, row):
                    if column_name == 'detail_id':
                        request_detail_id = value
                        # try:
                        #     with self.to_conn.cursor() as sub_cursor_req:
                        #         sub_cursor_req.execute(
                        #             f"SELECT 1 FROM {table_request_detail} WHERE id = %s",
                        #             (request_detail_id,)
                        #         )
                        #         exists = sub_cursor_req.fetchone() is not None
                        # except psycopg2.Error as e:
                        #     exists = False
                        #
                        # # If the request_id value doesn't exist, set it to a default value of 1
                        # if not exists:
                        #     request_detail_id = 1
                        row_json["request_detail_id"] = request_detail_id
                    elif column_name == 'creation_date':
                        row_json["creation_date"] = datetime.strftime(value, '%Y-%m-%dT%H:%M:%S.%fZ')
                    elif column_name == 'request_status':
                        for request_status, request_status_info in via_process_request_status_map.items():
                            if request_status == value:
                                for stage in tbl_stage:
                                    if stage['title'] == request_status_info['tbl_stage']:
                                        row_json["stage_id"] = stage['id']
                                for status in tbl_status:
                                    if status['title'] == request_status_info['tbl_status']:
                                        row_json["status_id"] = status['id']
                        if "stage_id" not in row_json:
                            row_json["stage_id"] = 20
                        if "status_id" not in row_json:
                            row_json["status_id"] = 20

                _all_db_values.append(row_json)

        print(f"Getting valid_request_detail_ids...")

        with self.to_conn.cursor() as cursor:
            cursor.execute(f"SELECT id FROM {table_request_detail}")
            valid_request_detail_ids = {row[0] for row in cursor.fetchall()}

        print(f"inserting history values of {tbl_request_history_table} length : ", len(_all_db_values))
        # Prepare data for insertion
        # data = [tuple(row.get(column, '') for column in _all_db_values[0].keys()) for row in _all_db_values]
        data = [tuple(row.get(column, '') for column in _all_db_values[0].keys()) for row in _all_db_values if
                row.get('request_detail_id') in valid_request_detail_ids]

        # Prepare the INSERT statement
        columns = ', '.join(_all_db_values[0].keys())
        insert_query = f"INSERT INTO {tbl_request_history_table} ({columns}) VALUES %s ON CONFLICT (id) DO NOTHING"

        # Execute the INSERT statement with execute_values()
        with self.to_conn.cursor() as cursor:
            try:
                execute_values(cursor, insert_query, data, page_size=1000)  # Adjust page_size as needed
                self.to_conn.commit()  # Commit the transaction
                print(f"Inserted {len(data)} rows into {tbl_request_history_table}")
            except psycopg2.Error as e:
                self.to_conn.rollback()  # Rollback in case of error
                print(f"Error inserting into {tbl_request_history_table}: {e}")

    def transfer_files(self):
        try:
            print("Transferring old core files to via-manager")
            source_table_name = "via_process"
            # Constructing the source table description
            source_table_desc = '{}.{}'.format(self.from_db_schema, source_table_name)
            # Query to select the iys_code column and base_doc_id, and group by iys_code
            select_query = f"""
                    SELECT JSON_BUILD_OBJECT(
                        'iys_code', iys_code,
                        'documents', JSON_AGG(
                            JSON_BUILD_OBJECT(
                                'base_doc_id', base_doc_id,
                                'base_doc_link', base_doc_link,
                                'consent_cm', consent_cm,
                                'consent_pd', consent_pd,
                                'created_date', creation_date
                            )
                        )
                    ) AS result
                    FROM (
                        SELECT DISTINCT ON (iys_code, base_doc_id, base_doc_link, consent_cm, consent_pd) 
                            iys_code, base_doc_id, base_doc_link, consent_cm, consent_pd, creation_date
                        FROM {source_table_desc}
                        WHERE base_doc_id IS NOT NULL 
                            AND base_doc_link IS NOT NULL 
                            AND NOT (consent_cm = false AND consent_pd = false)
                    ) AS subquery
                    GROUP BY iys_code;
                """

            with self.from_conn.cursor() as cursor:
                cursor.execute(select_query)
                records = cursor.fetchall()
                # Creating a dictionary to store data grouped by iys_code
                final_list = [list(x)[0] for x in records]
                final_list = json.dumps(final_list)
                final_list = json.loads(final_list)

                url = f"http://127.0.0.1:8000/api/create_form_by_iys_code/"
                response = requests.post(url, json=final_list)

                if response.status_code != 201:
                    # Handle error response
                    print('Files not transferred.')
                    print(response.text)
                else:
                    # Handle successful response
                    print('Files transferred successfully.')

        except Exception as err:
            print("Error during transfer_files: {}".format(err))

    def migrate_async(self):
        def make_request():
            return self.migrate()

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future = executor.submit(make_request)
            for completed_future in as_completed([future]):
                return_value = completed_future.result()
                return return_value

    def transfer_files_async(self):
        def make_request():
            return self.transfer_files()

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future = executor.submit(make_request)
            for completed_future in as_completed([future]):
                return_value = completed_future.result()
                return return_value

    def create_history_async(self):
        def make_request():
            return self.create_history()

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
            # self.migrate_async()
            # self.transfer_files_async()
            self.create_history()
