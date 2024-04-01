import hashlib
import multiprocessing.pool
import functools
import threading

import psycopg2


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


def solution1(S):
    # Her yöndeki okların oluşumlarını saymak için bir sözlük oluştur
    counts = {'^': 0, 'v': 0, '<': 0, '>': 0}
    for arrow in S:
        # Okun yöne göre sayısını artır
        counts[arrow] += 1
    # En fazla tekrar eden ok sayısını bul
    max_count = max(counts.values())
    # Tüm okların aynı yöne bakması için döndürülmesi gereken ok sayısını hesapla
    arrows_to_rotate = len(S) - max_count
    # Döndürülmesi gereken ok sayısını döndür
    return arrows_to_rotate


def solution2(A):
    A_str = str(A)  # Sayıyı stringe dönüştür, böylece rakamlarına erişebiliriz
    front_ptr = 0  # Başlangıçta sayının başındaki rakamın konumunu belirle
    back_ptr = len(A_str) - 1  # Başlangıçta sayının sonundaki rakamın konumunu belirle
    shuffled_digits = []  # Karıştırılmış rakamları saklamak için boş bir liste oluştur
    # İlk rakamı al ve listenin sonuna ekle
    # Ardından, sondaki rakamı baştaki rakamın hemen önüne ekle
    # Bu işlemi baş ve son rakamlar birbirine eşitlenene kadar tekrarla
    while front_ptr <= back_ptr:
        shuffled_digits.append(A_str[front_ptr])  # Baş rakamı ekle
        if front_ptr != back_ptr:  # Baş ve son rakamlar birbirine eşitse, son rakamı ekleme
            shuffled_digits.append(A_str[back_ptr])  # Son rakamı ekle
        front_ptr += 1  # İlerleyen pozisyonu güncelle
        back_ptr -= 1  # Geriye doğru pozisyonu güncelle
    shuffled_number = ''.join(shuffled_digits)  # Karıştırılmış rakamları birleştir ve string olarak al
    return int(shuffled_number)  # Karıştırılmış sayıyı tam sayıya dönüştürerek döndür


def solution4(A):
    A.sort()  # Diziyi artan sırada sırala
    n = len(A)  # Dizinin uzunluğunu al
    max_count = 0  # En fazla tamsayı sayısını saklayacak değişkeni başlat
    # İlk tamsayıyı seç ve ardından gelen tüm tamsayılarla karşılaştır
    for i in range(n):
        # İkinci tamsayıyı seç ve birinci tamsayıdan farkını hesapla
        for j in range(i + 1, n):
            diff = A[j] - A[i]  # İki tamsayı arasındaki farkı hesapla
            count = 2  # En az iki tamsayı seçilecek (i ve j)
            last_element = A[j]  # Son seçilen tamsayıyı sakla
            # Ardışık tamsayıları kontrol et ve farklarını kontrol et
            for k in range(j + 1, n):
                if A[k] - last_element == diff:  # Ardışık tamsayılar arasındaki fark kontrol edilir
                    count += 1  # Eğer fark eşitse, count değeri artırılır
                    last_element = A[k]  # Son seçilen tamsayıyı güncelle
            max_count = max(max_count, count)  # En fazla tamsayı sayısını güncelle
    return max_count  # En fazla tamsayı sayısını döndür


def make_tests():
    S = "v>>>vv"
    print(solution1(S)) # Çıktı 3 olmalı
    print(solution2(123456))  # Çıktı: 162534
    print(solution4([4, 7, 1, 5, 3]))  # Çıktı: 4

    # sniff(filter="ip", prn=packet_callback)

    # print(hash(42))  # Output: 42
    # print(hash("hello"))  # Output: -5559640482080474828
    # print(hash((1, 2, 3)))  # Output: 2528502973977326415
    #
    # # Lists are not hashable
    # try:
    #     print(hash([1, 2, 3]))
    # except TypeError as e:
    #     print(e)  # Output: unhashable type: 'list'
    #
    # # Creating a dictionary to store data
    # data_dict = {}
    #
    # # Sample data
    # data = ["apple", "banana", "cherry", "date"]
    #
    # # Storing data using hashed keys
    # for item in data:
    #     hashed_key = hash(item)
    #     data_dict[hashed_key] = item
    #
    # # Retrieving data using hashed keys
    # key_to_retrieve = hash("apple")
    # retrieved_data = data_dict.get(key_to_retrieve)
    #
    # if retrieved_data is not None:
    #     print("Retrieved data:", retrieved_data)
    # else:
    #     print("Data not found.")
    #
    # string_to_hash = "Hello, World!"
    # hash_object = hashlib.sha256(string_to_hash.encode())
    # hash_value = hash_object.hexdigest()
    # print(hash_value)
    #
    # if hashlib.sha256(string_to_hash.encode()).hexdigest() == hash_value:
    #     print("Veri doğrulandı.")
    # else:
    #     print("Veri doğrulanamadı.")
    #
    # string_to_hash = "Hello, World!"
    # hash_object = hashlib.md5(string_to_hash.encode())
    # hash_value = hash_object.hexdigest()
    # print(hash_value)
    #
    # # Veriyi doğrulama
    # if hashlib.md5(string_to_hash.encode()).hexdigest() == hash_value:
    #     print("Veri doğrulandı.")
    # else:
    #     print("Veri doğrulanamadı.")

    # test_parameters(1, 2, "turkay", name="John", age=30, city="New York")
    #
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
    #
    # print(numbers)
    # # numbers = set(sorted(numbers))
    # # print(numbers)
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
    #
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
    #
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
