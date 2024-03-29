import psycopg2
import threading

from db_connector import PostgresSQLCon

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
    # db_adaptor = PostgresSQLCon(config_from_data, config_to_data)
    # db_adaptor.migrate_tables()
    # if db_adaptor.is_connected_from():
    #     db_adaptor.disconnect_from()
    # if db_adaptor.is_connected_to():
    #     db_adaptor.disconnect_to()

    from functools import reduce

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even_numbers = list(map(lambda x: x % 2, numbers))
    # even_numbers = [x for x in numbers if x % 2 == 0]
    print(even_numbers)
    filtered_numbers = sorted(filter(lambda x: x % 2 == 0 if x != 5 else False, numbers))
    print(filtered_numbers)
    squared_numbers = list(map(lambda x: x ** 2, numbers))
    # squared_numbers = [x ** 2 for x in numbers]
    print(squared_numbers)
    reduced_numbers = reduce(lambda x, y: x * y, numbers)
    print(reduced_numbers)
    fruits = ['apple', 'banana', 'orange']
    for index, fruit in enumerate(fruits):
        print(index, fruit)

    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened_matrix = [x for row in matrix for x in row]
    print(flattened_matrix)  # Çıktı: [1, 2, 3, 4, 5, 6, 7, 8, 9]

    words = ["apple", "banana", "orange", "kiwi"]
    word_lengths = [len(word) for word in words]
    print(word_lengths)  # Çıktı: [5, 6, 6, 4]

    sentence = "hello world"
    capitalized_chars = [char.upper() for char in sentence]
    print(capitalized_chars)