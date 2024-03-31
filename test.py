import multiprocessing.pool
import functools
import unittest
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import requests
from sklearn.linear_model import LinearRegression
import calendar
from functools import reduce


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


def draw_plot():
    # Generate random data using NumPy
    np.random.seed(0)

    categories = ['A', 'B', 'C', 'D']
    values = np.random.randint(1, 100, size=len(categories))

    # Create a DataFrame from the data
    df = pd.DataFrame({'Category': categories, 'Values': values})

    # Plot the bar chart
    df.plot(kind='bar', x='Category', y='Values', color='skyblue')

    # Add title and labels
    plt.title('Simple Bar Chart with NumPy')
    plt.xlabel('Category')
    plt.ylabel('Values')

    # Show the plot
    plt.show()
    # Creating a NumPy array from a list
    my_list = [1, 2, 3, 4, 5]
    my_array = np.array(my_list)

    print("NumPy array from list:")
    print(my_array)

    # Creating a NumPy array using arange
    # arange(start, stop, step)
    my_array2 = np.arange(1, 10, 2)

    print("\nNumPy array using arange:")
    print(my_array2)

    # Creating a NumPy array of zeros
    zeros_array = np.zeros(5)

    print("\nNumPy array of zeros:")
    print(zeros_array)

    # Creating a NumPy array of ones
    ones_array = np.ones((2, 3))

    print("\nNumPy array of ones:")
    print(ones_array)

    # Creating a NumPy array with random values
    random_array = np.random.rand(3, 2)

    print("\nNumPy array with random values:")
    print(random_array)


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


def get_weather_data(api_key, city_name='Ankara', country_code='TR', start_date='2013-01-01', end_date='2023-12-31'):
    # Define the API endpoint for historical weather data
    url = f'http://api.openweathermap.org/data/2.5/onecall/timemachine?lat=39.9334&lon=32.8597&start={start_date}&end={end_date}&appid={api_key}'

    # Send a GET request to the API endpoint
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code == 200:
        # Convert the JSON response to a DataFrame
        data = response.json()
        weather_data = pd.DataFrame(data['hourly'])

        # Convert Unix timestamp to datetime
        weather_data['dt'] = pd.to_datetime(weather_data['dt'], unit='s')

        # Rename columns
        weather_data.rename(columns={'dt': 'Date', 'temp': 'Temperature'}, inplace=True)

        # Extract dates and temperatures
        dates = weather_data['Date']
        temperatures = weather_data['Temperature']

        return dates, temperatures
    else:
        print("Failed to retrieve weather data. Status code:", response.status_code)
        return None, None


def forecast_weather():
    # Generate sample historical weather data
    weather_data = None

    api_key = 'YOUR_API_KEY'
    dates, temperatures = get_weather_data(api_key)
    if dates is not None and temperatures is not None:
        weather_data = pd.DataFrame({'Date': dates, 'Temperature': temperatures})
        print(weather_data.head())

    if not weather_data:
        print("Generating dummy weather data")
        np.random.seed(0)
        dates = pd.date_range(start='2013-01-01', end='2023-12-31', freq='D')
        temperature = np.random.normal(loc=20, scale=5, size=len(dates))
        weather_data = pd.DataFrame({'Date': dates, 'Temperature': temperature})

    # Sample data for the next year
    next_year_dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    next_year_data = pd.DataFrame({'Date': next_year_dates})

    # Extract month and day features from historical data
    weather_data['Month'] = weather_data['Date'].dt.month
    weather_data['Day'] = weather_data['Date'].dt.day

    # Extract month and day features from data for the next year
    next_year_data['Month'] = next_year_data['Date'].dt.month
    next_year_data['Day'] = next_year_data['Date'].dt.day

    # Perform linear regression for each day
    forecasted_temperatures = []
    for month in range(1, 13):
        num_days = calendar.monthrange(2024, month)[1]  # Get the number of days in the month
        for day in range(1, num_days + 1):  # Iterate over each day in the month
            # Filter data for the current month and day
            X_train = weather_data[(weather_data['Month'] == month) & (weather_data['Day'] == day)][['Day']]
            y_train = weather_data[(weather_data['Month'] == month) & (weather_data['Day'] == day)]['Temperature']

            # If there are no samples available for training, skip this day
            if len(X_train) == 0 or len(y_train) == 0:
                continue

            # Train linear regression model
            model = LinearRegression()
            model.fit(X_train, y_train)

            # Predict temperature for the next year
            X_test = next_year_data[(next_year_data['Month'] == month) & (next_year_data['Day'] == day)][['Day']]

            # If there are no samples available for prediction, skip this day
            if len(X_test) == 0:
                continue

            forecasted_temperatures.extend(model.predict(X_test))

    # Add forecasted temperatures to data for the next year
    next_year_data['Temperature'] = forecasted_temperatures

    # Display forecasted temperatures for the next year
    print("Forecasted temperatures for the next year:")
    print(next_year_data)


from selenium import webdriver


def add(a, b):
    return a + b


class TestAdd(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)  # Test add function with positive numbers

    def test_add_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)  # Test add function with negative numbers

    def test_add_mixed_numbers(self):
        self.assertEqual(add(2, -3), -1)  # Test add function with mixed positive and negative numbers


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


def make_tests():
    # Create a test suite
    test_suite = unittest.TestLoader().loadTestsFromTestCase(TestWebApplication)
    # Run the test suite
    test_result = unittest.TextTestRunner().run(test_suite)
    # Check if the test was successful
    if test_result.wasSuccessful():
        print("Tests passed successfully!")
    else:
        print("Tests failed!")

    # test_parameters(1, 2, "turkay", name="John", age=30, city="New York")

    # numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 6, 1, 2, 3, 4, 5, 11]
    # target = 6
    # result = binary_search(numbers, target)
    #
    # if result != -1:
    #     print(f"Element {target} is present at index {result}.")
    # else:
    #     print(f"Element {target} is not present in the array.")
    #
    # arr = [1, 2, 'apple', 'banana', 'cherry', 'date', 'fig', 'grape', 'kiwi', 3, 4]
    # target = 'cherry'
    # result = binary_search(arr, target)
    #
    # if result != -1:
    #     print(f"String '{target}' is present at index {result}.")
    # else:
    #     print(f"String '{target}' is not present in the array.")

    # print(numbers)
    # numbers = set(sorted(numbers))
    # print(numbers)
    #
    # list1 = [1, 2, 3, 4, 5]
    # list2 = [4, 5, 6, 7, 8]
    # # Convert lists to sets and find the intersection
    # intersection_set = set(list1).intersection(set(list2))
    # intersection_list = list(set(list1) & set(list2))
    # print(intersection_set)
    # print(intersection_list)
    # union_set = set(list1).union(set(list2))
    # union_list = list(set(list1 + list2))
    # print(union_set)
    # print(union_list)

    # numbers.remove(3)
    # numbers.sort(reverse=True)
    # numbers[2] = 111
    # print(numbers)
    # numbers.pop(-1)
    # print(numbers)
    #
    # my_tuple = (1, 2, 3, 4, 5)
    # sorted_tuple = sorted(my_tuple, reverse=True)
    # my_list = list(my_tuple)
    # my_list[2] = 111
    # my_tuple = tuple(my_list)
    # print(my_tuple)
    # new_tuple = my_tuple[:-1]
    # print(new_tuple)
    #
    # my_set = {1, 2, 3, 4, 5}
    # my_set.add(6)
    # my_set.add(6)
    # my_set.add(6)
    # my_set.remove(3)
    # print(my_set)
    # my_set.pop()
    # print(my_set)

    # numbers_reversed = numbers[::-1]  # step of -1
    #
    # even_numbers_map = list(map(lambda x: x % 2, numbers))
    # filtered_numbers = sorted(filter(lambda x: x % 2 == 0, numbers), reverse=True)
    # even_numbers = [x for x in numbers if x % 2 == 0]
    #
    # squared_numbers = list(map(lambda x: x ** 2, numbers))
    # squared_numbers = [x ** 2 for x in numbers]
    # print(squared_numbers)
    #
    # # reduced_numbers = reduce(lambda x, y: x * y, numbers)
    # # print(reduced_numbers)
    #
    # # fruits = ['apple', 'banana', 'orange']
    # # for index, fruit in enumerate(fruits):
    # #     print(index, fruit)
    #
    # matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # flattened_matrix = [x for row in matrix for x in row]
    # # print(flattened_matrix)  # Çıktı: [1, 2, 3, 4, 5, 6, 7, 8, 9]
    #
    # words = ["apple", "banana", "orange", "kiwi"]
    # word_lengths = [len(word) for word in words]
    #
    # sentence = "hello world"
    # capitalized_chars = [char.upper() for char in sentence]
    #
    # records = ([1, 2, 3, 4, 5], [6, 7, 8, 9, 10])
    # final_list = [list(x)[0] for x in records]
    # print(final_list)
    #
    # # a, b = 0, 1
    # # for i in range(10):
    # #     print(a)  # Print the current Fibonacci number
    # #     a, b = b, a + b
    #
    # my_car = Car("SUV", "Gasoline", "Toyota")
    # print("Name:", my_car.get_name())
    # print("Fuel Type:", my_car.get_fuel_type())
    # print("Brand:", my_car.get_brand())
