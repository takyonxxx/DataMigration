import unittest
# from scapy.all import ARP, Ether, srp, sniff, IP, TCP, UDP
from selenium import webdriver
import threading
import psycopg2


class Vehicle:
    def __init__(self, name):
        print("Vehicle init")
        self.name = name

    def get_name(self):
        return self.name


class Engine:
    def __init__(self, fuel_type):
        print("Engine init")
        self.fuel_type = fuel_type

    def get_fuel_type(self):
        return self.fuel_type


class Car(Vehicle, Engine):
    def __init__(self, name, fuel_type, brand):
        print("Car init")
        super().__init__(name)  # Call Vehicle's __init__() method
        Engine.__init__(self, fuel_type)  # Call Engine's __init__() method directly
        self.brand = brand

    def get_brand(self):
        return self.brand


def test_parameters(*args, **kwargs):
    age_value = kwargs.get("age")
    print("Age value:", age_value)

    print("Positional arguments (*args):")
    for arg in args:
        print(arg)

    print("\nKeyword arguments (**kwargs):")
    for key, value in kwargs.items():
        print(f"{key}: {value}")


def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2  # always returns an integer resul
        # Check if target is present at mid
        if arr[mid] == target:
            return mid
        # If target is greater, ignore left half
        elif arr[mid] < target:
            left = mid + 1
        # If target is smaller, ignore right half
        else:
            right = mid - 1
    # If target is not found in the array
    return -1


# def packet_callback(packet):
#     if packet.haslayer(IP):  # Filter packets that have IP layer
#         ip_packet = packet[IP]
#         if packet.haslayer(TCP):  # Filter TCP packets
#             tcp_packet = packet[TCP]
#             print("TCP Packet:")
#             print(f"Source IP: {ip_packet.src}, Source Port: {tcp_packet.sport}")
#             print(f"Destination IP: {ip_packet.dst}, Destination Port: {tcp_packet.dport}")
#             print(f"TCP Flags: {tcp_packet.flags}")
#             print(f"Payload: {tcp_packet.payload}")
#         elif packet.haslayer(UDP):  # Filter UDP packets
#             udp_packet = packet[UDP]
#             print("UDP Packet:")
#             print(f"Source IP: {ip_packet.src}, Source Port: {udp_packet.sport}")
#             print(f"Destination IP: {ip_packet.dst}, Destination Port: {udp_packet.dport}")
#             print(f"Payload: {udp_packet.payload}")


class TestWebApplication(unittest.TestCase):
    def setUp(self):
        # Create an instance of the Chrome WebDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()  # Maximize the browser window

    def test_if_has_link(self):
        # Open the web application
        self.driver.get("http://www.example.com")

        # Verify that the title of the page is "Example Domain"
        self.assertEqual(self.driver.title, "Example Domain", "Page title doesn't match expected")

        # Find all elements on the page
        elements = self.driver.find_elements("xpath", "//a")

        # Check if any element has an href attribute and print them
        href_links = [element.get_attribute("href") for element in elements if element.get_attribute("href")]
        if href_links:
            print("Found the following href links:")
            for href_link in href_links:
                print(href_link)
                if "iana.org" in href_link:
                    break
            else:
                self.fail("No href links containing 'iana.org' found on the page.")
        else:
            self.fail("No href links found on the page.")

    def tearDown(self):
        # Close the browser window
        self.driver.quit()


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


def make_tests():
    # sniff(filter="ip", prn=packet_callback)

    # # Create a test suite
    # test_suite = unittest.TestLoader().loadTestsFromTestCase(TestWebApplication)
    # # Run the test suite
    # test_result = unittest.TextTestRunner().run(test_suite)
    # # Check if the test was successful
    # if test_result.wasSuccessful():
    #     print("Tests passed successfully!")
    # else:
    #     print("Tests failed!")

    test_parameters(1, 2, "turkay", name="John", age=30, city="New York")

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 6, 1, 2, 3, 4, 5, 11]
    target = 6
    result = binary_search(numbers, target)

    if result != -1:
        print(f"Element {target} is present at index {result}.")
    else:
        print(f"Element {target} is not present in the array.")

    arr = [1, 2, 'apple', 'banana', 'cherry', 'date', 'fig', 'grape', 'kiwi', 3, 4]
    target = 'cherry'
    result = binary_search(arr, target)

    if result != -1:
        print(f"String '{target}' is present at index {result}.")
    else:
        print(f"String '{target}' is not present in the array.")

    print(numbers)
    # numbers = set(sorted(numbers))
    # print(numbers)

    list1 = [1, 2, 3, 4, 5]
    list2 = [4, 5, 6, 7, 8]
    # Convert lists to sets and find the intersection
    intersection_set = set(list1).intersection(set(list2))
    intersection_list = list(set(list1) & set(list2))
    print(intersection_set)
    print(intersection_list)
    union_set = set(list1).union(set(list2))
    union_list = list(set(list1 + list2))
    print(union_set)
    print(union_list)

    numbers.remove(3)
    numbers.sort(reverse=True)
    numbers[2] = 111
    print(numbers)
    numbers.pop(-1)
    print(numbers)

    my_tuple = (1, 2, 3, 4, 5)
    sorted_tuple = sorted(my_tuple, reverse=True)
    my_list = list(my_tuple)
    my_list[2] = 111
    my_tuple = tuple(my_list)
    print(my_tuple)
    new_tuple = my_tuple[:-1]
    print(new_tuple)

    my_set = {1, 2, 3, 4, 5}
    my_set.add(6)
    my_set.add(6)
    my_set.add(6)
    my_set.remove(3)
    print(my_set)
    my_set.pop()
    print(my_set)

    numbers_reversed = numbers[::-1]  # step of -1

    even_numbers_map = list(map(lambda x: x % 2, numbers))
    filtered_numbers = sorted(filter(lambda x: x % 2 == 0, numbers), reverse=True)
    even_numbers = [x for x in numbers if x % 2 == 0]

    squared_numbers = list(map(lambda x: x ** 2, numbers))
    squared_numbers = [x ** 2 for x in numbers]
    print(squared_numbers)

    # reduced_numbers = reduce(lambda x, y: x * y, numbers)
    # print(reduced_numbers)

    # fruits = ['apple', 'banana', 'orange']
    # for index, fruit in enumerate(fruits):
    #     print(index, fruit)

    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened_matrix = [x for row in matrix for x in row]
    # print(flattened_matrix)  # Çıktı: [1, 2, 3, 4, 5, 6, 7, 8, 9]

    words = ["apple", "banana", "orange", "kiwi"]
    word_lengths = [len(word) for word in words]

    sentence = "hello world"
    capitalized_chars = [char.upper() for char in sentence]

    records = ([1, 2, 3, 4, 5], [6, 7, 8, 9, 10])
    final_list = [list(x)[0] for x in records]
    print(final_list)

    # a, b = 0, 1
    # for i in range(10):
    #     print(a)  # Print the current Fibonacci number
    #     a, b = b, a + b

    my_car = Car("SUV", "Gasoline", "Toyota")
    print("Name:", my_car.get_name())
    print("Fuel Type:", my_car.get_fuel_type())
    print("Brand:", my_car.get_brand())
