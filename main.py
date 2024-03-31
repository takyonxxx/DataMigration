import sys
import threading
import warnings

import psycopg2
from urllib3.exceptions import NotOpenSSLWarning

from db_connector import PostgresSQLCon
from test import make_tests

warnings.filterwarnings("ignore", category=NotOpenSSLWarning)

# old via core db
config_from_data = {
    "uri": "10.10.16.51",
    "db_name": "subscription_sandbox",
    "db_schema": "iys",
    "username": "yugabyte",
    "password": "",
    "port": 5433
}

# config_from_data = {
#     "uri": "10.10.17.91",
#     "db_name": "subscription",
#     "db_schema": "iys",
#     "username": "yugabyte",
#     "password": "",
#     "port": 5433
# }

# new via core db
config_to_data = {
    "uri": "10.10.15.245",
    "db_name": "via_stg_db",
    "db_schema": "core",
    "username": "via_db_stg",
    "password": "2b4m0;q,hM/J",
    "port": 5000
}


# db_thread = threading.Thread(target=test_db_connection, args=(config_from_data,))
# db_thread.start()
class TestDBConnectionThread(threading.Thread):
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.connection_successful = False
        self._stop_event = threading.Event()

    def stop(self):
        self._stop_event.set()

    def run(self):
        try:
            # Attempt to establish a connection to the old database
            with psycopg2.connect(dbname=self.config.get("db_name", ""),
                                  user=self.config.get("username", ""),
                                  password=self.config.get("password", ""),
                                  host=self.config.get("uri", ""),
                                  port=self.config.get("port", 5432),
                                  connect_timeout=3) as conn:
                # Check if the connection is successful
                if conn:
                    print(
                        f'Connected to: {self.config.get("uri", "")}:{self.config.get("port", 5432)}/{self.config.get("db_name", "")}/{self.config.get("db_schema", "")}')
                    self.connection_successful = True
        except Exception as e:
            print(str(e))


def signal_handler(sig, frame):
    print(f"Received signal {sig}. Exiting...")
    sys.exit(0)


if __name__ == '__main__':
    make_tests()

    # test_thread = TestDBConnectionThread(config_from_data)
    # test_thread.start()
    # test_thread.join(timeout=3)  # Wait for the thread to finish or timeout after 3 seconds
    #
    # if test_thread.is_alive():
    #     print("Connection test timed out.")
    # else:
    #     if test_thread.connection_successful:
    #         print("Connection successful!")
    #         db_adaptor = PostgresSQLCon(config_from_data, config_to_data)
    #         db_adaptor.migrate_tables()
    #         if db_adaptor.is_connected_from():
    #             db_adaptor.disconnect_from()
    #         if db_adaptor.is_connected_to():
    #             db_adaptor.disconnect_to()
    #     else:
    #         print("Connection failed.")

    # print("Press Ctrl+C to exit.")
    # # SIGINT (Ctrl+C) sinyalini işleme bağlama
    # signal.signal(signal.SIGINT, signal_handler)
    # while True:
    #     time.sleep(1)
