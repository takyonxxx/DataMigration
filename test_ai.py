import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import calendar

import requests
from nltk.tokenize import word_tokenize
import spacy
from sklearn.linear_model import LinearRegression
from tensorflow.keras.preprocessing.text import Tokenizer
from transformers import BertTokenizer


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


def test_tokenizer():
    text = "Tokenization is a key task in natural language processing."
    tokens = word_tokenize(text)
    print(tokens)

    nlp = spacy.load("en_core_web_sm")
    text = "Tokenization is a key task in natural language processing."
    doc = nlp(text)
    tokens = [token.text for token in doc]
    print(tokens)

    text = ["Tokenization is a key task in natural language processing."]
    tokenizer = Tokenizer()
    tokenizer.fit_on_texts(text)
    tokens = tokenizer.texts_to_sequences(text)
    print(tokens)

    tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
    text = "Tokenization is a key task in natural language processing."
    tokens = tokenizer.tokenize(text)
    print(tokens)
