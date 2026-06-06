class Book:
    def __init__(self, title):
        self.title = title
        self.available = True

    def get_info(self):
        holat = "Mavjud" if self.available else "Band"
        return f"{self.title} - {holat}"


class LibraryStudent:
    def __init__(self, name):
        self.name = name
        self.books = []

    def borrow_book(self, book):
        if book.available:
            book.available = False
            self.books.append(book)
            print(f"{book.title} kitobi olindi")
        else:
            print("Kitob band")

    def show_books(self):
        print("\nOlingan kitoblar:")
        for book in self.books:
            print(book.title)


class Library:
    def __init__(self):
        self.books = [
            Book("Python Asoslari"),
            Book("OOP"),
            Book("Django"),
            Book("SQL")
        ]

    def show_books(self):
        for i, book in enumerate(self.books, 1):
            print(i, book.get_info())


def library_system():
    student = LibraryStudent(input("Ismingiz: "))
    library = Library()

    print("\nKitoblar:")
    library.show_books()

    choice = int(input("Kitob tanlang: "))
    student.borrow_book(library.books[choice - 1])
    student.show_books()


class Course:
    def __init__(self, name):
        self.name = name

    def get_info(self):
        return self.name


class UniversityStudent:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def enroll_course(self, course):
        self.courses.append(course)
        print("Kursga yozildingiz")

    def show_courses(self):
        print("\nKurslaringiz:")
        for course in self.courses:
            print(course.name)


class University:
    def __init__(self):
        self.courses = [
            Course("Python"),
            Course("Java"),
            Course("Web Dasturlash"),
            Course("Database")
        ]

    def show_courses(self):
        for i, course in enumerate(self.courses, 1):
            print(i, course.get_info())


def university_system():
    student = UniversityStudent(input("Ismingiz: "))
    university = University()

    print("\nKurslar:")
    university.show_courses()

    choice = int(input("Kurs tanlang: "))
    student.enroll_course(university.courses[choice - 1])
    student.show_courses()


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_info(self):
        return f"{self.name} - {self.price} so'm"


class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = []

    def add_to_cart(self, product):
        self.cart.append(product)
        print("Mahsulot savatga qo'shildi")

    def show_cart(self):
        total = 0
        print("\nSavat:")
        for product in self.cart:
            print(product.get_info())
            total += product.price
        print("Jami:", total, "so'm")


class Store:
    def __init__(self):
        self.products = [
            Product("Telefon", 2500000),
            Product("Noutbuk", 7000000),
            Product("Quloqchin", 300000),
            Product("Sichqoncha", 150000)
        ]

    def show_products(self):
        for i, product in enumerate(self.products, 1):
            print(i, product.get_info())


def store_system():
    customer = Customer(input("Ismingiz: "))
    store = Store()

    print("\nMahsulotlar:")
    store.show_products()

    choice = int(input("Mahsulot tanlang: "))
    customer.add_to_cart(store.products[choice - 1])
    customer.show_cart()


class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Pul qo'shildi")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Pul yechildi")
        else:
            print("Mablag' yetarli emas")

    def show_balance(self):
        print("Balans:", self.balance)


class Client:
    def __init__(self, name):
        self.name = name
        self.account = Account(1000000)


def bank_system():
    client = Client(input("Ismingiz: "))

    print("\n1. Pul qo'shish")
    print("2. Pul yechish")

    choice = int(input("Tanlang: "))
    amount = int(input("Summa: "))

    if choice == 1:
        client.account.deposit(amount)
    else:
        client.account.withdraw(amount)

    client.account.show_balance()


class Doctor:
    def __init__(self, name, speciality):
        self.name = name
        self.speciality = speciality

    def get_info(self):
        return f"{self.name} - {self.speciality}"


class Patient:
    def __init__(self, name):
        self.name = name

    def book_doctor(self, doctor):
        print(f"\n{doctor.name} qabuliga yozildingiz")


class Hospital:
    def __init__(self):
        self.doctors = [
            Doctor("Karim aka", "Terapevt"),
            Doctor("Ali aka", "Stomatolog"),
            Doctor("Dilbar opa", "LOR"),
            Doctor("Jasur aka", "Kardiolog")
        ]

    def show_doctors(self):
        for i, doctor in enumerate(self.doctors, 1):
            print(i, doctor.get_info())


def hospital_system():
    patient = Patient(input("Ismingiz: "))
    hospital = Hospital()

    print("\nDoktorlar:")
    hospital.show_doctors()

    choice = int(input("Doktor tanlang: "))
    patient.book_doctor(hospital.doctors[choice - 1])


class Subject:
    def __init__(self, name):
        self.name = name

    def get_info(self):
        return self.name


class SchoolStudent:
    def __init__(self, name):
        self.name = name
        self.subject = None
        self.grade = 0

    def choose_subject(self, subject):
        self.subject = subject
        print("Fan tanlandi")

    def set_grade(self, grade):
        self.grade = grade

    def show_info(self):
        print("O'quvchi:", self.name)
        print("Fan:", self.subject.name)
        print("Baho:", self.grade)


class School:
    def __init__(self):
        self.subjects = [
            Subject("Matematika"),
            Subject("Ingliz tili"),
            Subject("Informatika"),
            Subject("Fizika")
        ]

    def show_subjects(self):
        for i, subject in enumerate(self.subjects, 1):
            print(i, subject.get_info())


def school_system():
    student = SchoolStudent(input("Ismingiz: "))
    school = School()

    print("\nFanlar:")
    school.show_subjects()

    choice = int(input("Fan tanlang: "))
    student.choose_subject(school.subjects[choice - 1])

    grade = int(input("Baho kiriting: "))
    student.set_grade(grade)

    student.show_info()


class Car:
    def __init__(self, model, price):
        self.model = model
        self.price = price
        self.available = True

    def get_info(self):
        holat = "Bo'sh" if self.available else "Band"
        return f"{self.model} - {self.price} so'm/kun - {holat}"


class RentCustomer:
    def __init__(self, name):
        self.name = name
        self.car = None

    def rent_car(self, car):
        if car.available:
            car.available = False
            self.car = car
            print("Mashina ijaraga olindi")
        else:
            print("Mashina band")

    def show_info(self):
        print("Mijoz:", self.name)
        print("Mashina:", self.car.model)


class RentalCompany:
    def __init__(self):
        self.cars = [
            Car("Cobalt", 300000),
            Car("Malibu", 500000),
            Car("Tracker", 600000),
            Car("Gentra", 350000)
        ]

    def show_cars(self):
        for i, car in enumerate(self.cars, 1):
            print(i, car.get_info())


def car_rental_system():
    customer = RentCustomer(input("Ismingiz: "))
    company = RentalCompany()

    print("\nMashinalar:")
    company.show_cars()

    choice = int(input("Mashina tanlang: "))
    customer.rent_car(company.cars[choice - 1])
    customer.show_info()


class Room:
    def __init__(self, number, price):
        self.number = number
        self.price = price
        self.available = True

    def get_info(self):
        holat = "Bo'sh" if self.available else "Band"
        return f"{self.number}-xona - {self.price} so'm - {holat}"


class Guest:
    def __init__(self, name):
        self.name = name
        self.room = None

    def book_room(self, room):
        if room.available:
            room.available = False
            self.room = room
            print("Xona band qilindi")
        else:
            print("Xona band")

    def show_info(self):
        print("Mehmon:", self.name)
        print("Xona:", self.room.number)


class Hotel:
    def __init__(self):
        self.rooms = [
            Room(101, 250000),
            Room(102, 300000),
            Room(201, 400000),
            Room(202, 500000)
        ]

    def show_rooms(self):
        for i, room in enumerate(self.rooms, 1):
            print(i, room.get_info())


def hotel_system():
    guest = Guest(input("Ismingiz: "))
    hotel = Hotel()

    print("\nXonalar:")
    hotel.show_rooms()

    choice = int(input("Xona tanlang: "))
    guest.book_room(hotel.rooms[choice - 1])
    guest.show_info()


class Movie:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def get_info(self):
        return f"{self.title} - {self.price} so'm"


class Ticket:
    def __init__(self, movie, owner):
        self.movie = movie
        self.owner = owner

    def show_ticket(self):
        print("\nChipta")
        print("Ism:", self.owner)
        print("Film:", self.movie.title)
        print("Narx:", self.movie.price)


class Cinema:
    def __init__(self):
        self.movies = [
            Movie("Avatar", 50000),
            Movie("Titanic", 40000),
            Movie("Interstellar", 60000),
            Movie("Spider Man", 55000)
        ]

    def show_movies(self):
        for i, movie in enumerate(self.movies, 1):
            print(i, movie.get_info())


def cinema_system():
    name = input("Ismingiz: ")
    cinema = Cinema()

    print("\nFilmlar:")
    cinema.show_movies()

    choice = int(input("Film tanlang: "))
    ticket = Ticket(cinema.movies[choice - 1], name)
    ticket.show_ticket()


class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def finish_task(self):
        self.done = True

    def get_info(self):
        holat = "Bajarilgan" if self.done else "Jarayonda"
        return f"{self.title} - {holat}"


class Member:
    def __init__(self, name):
        self.name = name
        self.task = None

    def choose_task(self, task):
        self.task = task
        print("Vazifa tanlandi")

    def finish_my_task(self):
        self.task.finish_task()
        print("Vazifa bajarildi")

    def show_info(self):
        print("A'zo:", self.name)
        print("Vazifa:", self.task.get_info())


class Project:
    def __init__(self):
        self.tasks = [
            Task("Login oynasi"),
            Task("Menu yaratish"),
            Task("Database ulash"),
            Task("Dizayn qilish")
        ]

    def show_tasks(self):
        for i, task in enumerate(self.tasks, 1):
            print(i, task.get_info())


def project_system():
    member = Member(input("Ismingiz: "))
    project = Project()

    print("\nVazifalar:")
    project.show_tasks()

    choice = int(input("Vazifa tanlang: "))
    member.choose_task(project.tasks[choice - 1])

    answer = input("Vazifani bajardingizmi? ha/yo'q: ")

    if answer == "ha":
        member.finish_my_task()

    member.show_info()


while True:
    print("\n====== OOP LOYIHALAR ======")
    print("1. Kutubxona tizimi")
    print("2. Universitet kurs tizimi")
    print("3. Onlayn do'kon tizimi")
    print("4. Bank tizimi")
    print("5. Kasalxona tizimi")
    print("6. Maktab tizimi")
    print("7. Avtomobil ijarasi tizimi")
    print("8. Mehmonxona tizimi")
    print("9. Kino chipta tizimi")
    print("10. Guruh loyihasi boshqaruv tizimi")
    print("0. Chiqish")

    choice = int(input("Loyiha tanlang: "))

    if choice == 1:
        library_system()
    elif choice == 2:
        university_system()
    elif choice == 3:
        store_system()
    elif choice == 4:
        bank_system()
    elif choice == 5:
        hospital_system()
    elif choice == 6:
        school_system()
    elif choice == 7:
        car_rental_system()
    elif choice == 8:
        hotel_system()
    elif choice == 9:
        cinema_system()
    elif choice == 10:
        project_system()
    elif choice == 0:
        print("Dastur tugadi")
        break
    else:
        print("Noto'g'ri tanlov")

