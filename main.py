import psycopg2
import threading

from db_connector import PostgresSQLCon


def test_connection(config):
    # Extract connection parameters for the old database
    uri = config.get("uri", "")
    db_name = config.get("db_name", "")
    db_schema = config.get("db_schema", "")
    username = config.get("username", "")
    password = config.get("password", "")
    port = config.get("port", 5432)

    try:
        # Attempt to establish a connection to the old database
        with psycopg2.connect(dbname=db_name,
                              user=username,
                              password=password,
                              host=uri,
                              port=port) as conn:
            # Check if the connection is successful
            if conn:
                print(f'Connected to: {uri}:{port}/{db_name}/{db_schema}')
    except Exception as e:
        print(f'Failed to connect to the old database: {e}')


if __name__ == '__main__':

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

    # db_thread = threading.Thread(target=test_connection, args=(config_from_data,))
    # db_thread.start()

    db_adaptor = PostgresSQLCon(config_from_data, config_to_data)
    db_adaptor.migrate_tables()
    if db_adaptor.is_connected_from():
        db_adaptor.disconnect_from()
    if db_adaptor.is_connected_to():
        db_adaptor.disconnect_to()
