import psycopg2


class DBTourism:

    def __init__(self):
        self.DB_CONNECTION = psycopg2.connect(
            dbname='tourism_db',
            user='postgres',
            password='123456',
            host='localhost',
            port=5432
        )

        self.cursor = self.DB_CONNECTION.cursor()
        self.create_tables()
        self.insert_sample_data()

    def create_tables(self):

        try:
            create_people_table = """
                CREATE TABLE IF NOT EXISTS people (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) UNIQUE NOT NULL,
                    age INTEGER                
                )
            """

            create_country_table = """
                CREATE TABLE IF NOT EXISTS countries (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) UNIQUE NOT NULL,
                    continent VARCHAR(50)
                )
            """

            create_city_table = """
                CREATE TABLE IF NOT EXISTS cities (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    country_id INTEGER REFERENCES countries(id) ON DELETE CASCADE,
                    UNIQUE(name, country_id)
                )
            """

            create_travel_table = """
                CREATE TABLE IF NOT EXISTS travels (
                    id SERIAL PRIMARY KEY,
                    person_id INTEGER REFERENCES people(id) ON DELETE CASCADE,
                    country_id INTEGER REFERENCES countries(id) ON DELETE CASCADE,
                    UNIQUE(person_id, country_id)
                )
            """

            create_visit_table = """
                CREATE TABLE IF NOT EXISTS visited_cities (
                    travel_id INTEGER REFERENCES travels(id) ON DELETE CASCADE,
                    city_id INTEGER REFERENCES cities(id) ON DELETE CASCADE,
                    PRIMARY KEY (travel_id, city_id)
                )
            """

            self.cursor.execute(create_people_table)
            self.cursor.execute(create_country_table)
            self.cursor.execute(create_city_table)
            self.cursor.execute(create_travel_table)
            self.cursor.execute(create_visit_table)

            self.DB_CONNECTION.commit()
            print("Таблицы  в базе данных 'tourism_db' созданы успешно!")

        except Exception as e:

            print(f" Ошибка при создании таблиц: {e}")
            self.DB_CONNECTION.rollback()

    def insert_sample_data(self):

        try:

            countries = [
                ('Россия', 'Европа'),
                ('Франция', 'Европа'),
                ('Италия', 'Европа'),
                ('Япония', 'Азия'),
                ('США', 'Северная Америка')
            ]

            for country in countries:
                self.cursor.execute(
                    "INSERT INTO countries (name, continent) VALUES (%s, %s)",
                    country
                )

            cities_data = [
                ('Москва', 1),
                ('Санкт-Петербург', 1),
                ('Париж', 2),
                ('Марсель', 2),
                ('Рим', 3),
                ('Милан', 3),
                ('Токио', 4),
                ('Киото', 4),
                ('Нью-Йорк', 5),
                ('Лос-Анджелес', 5)
            ]

            for city in cities_data:
                self.cursor.execute(
                    "INSERT INTO cities (name, country_id) VALUES (%s, %s)",
                    city
                )

            people_data = [
                ('Иван Петров', 30),
                ('Мария Сидорова', 25),
                ('Алексей Кузнецов', 35),
                ('Анна Васильева', 28)
            ]

            for person in people_data:
                self.cursor.execute(
                    "INSERT INTO people (name, age) VALUES (%s, %s)",
                    person
                )

            travels_data = [
                (1, 2),
                (2, 3),
                (3, 4),
                (1, 5),
                (4, 2)
            ]

            for travel in travels_data:
                self.cursor.execute(
                    "INSERT INTO travels (person_id, country_id) VALUES (%s, %s)",
                    travel
                )

            visited_cities_data = [
                (1, 3),
                (1, 4),
                (2, 5),
                (2, 6),
                (3, 7),
                (3, 8),
                (5, 3),
                (5, 4)
            ]

            for vc in visited_cities_data:
                self.cursor.execute(
                    "INSERT INTO visited_cities (travel_id, city_id) VALUES (%s, %s)",
                    vc
                )

            self.DB_CONNECTION.commit()
            print("Тестовые данные добавлены в таблицы!")

        except Exception as e:
            print(f" Ошибка при добавлении тестовых данных: {e}")
            self.DB_CONNECTION.rollback()

    def add_person(self):

        try:
            name = input("Имя и фамилия: ")
            age = int(input("Возраст: "))

            self.cursor.execute(
                "INSERT INTO people (name, age) VALUES (%s, %s) ON CONFLICT DO NOTHING",
                (name, age)
            )
            self.DB_CONNECTION.commit()
            print(f"Человек '{name}' добавлен!")

        except Exception as e:
            print(f" Ошибка: {e}")
            self.DB_CONNECTION.rollback()

    def add_country(self):

        try:
            name = input("Название страны: ")
            continent = input("Континент: ")

            self.cursor.execute(
                "INSERT INTO countries (name, continent) VALUES (%s, %s) ON CONFLICT DO NOTHING",
                (name, continent)
            )
            self.DB_CONNECTION.commit()
            print(f"Страна '{name}' добавлена!")

        except Exception as e:
            print(f" Ошибка: {e}")
            self.DB_CONNECTION.rollback()

    def add_city(self):

        try:
            name = input("Название города: ")

            self.cursor.execute("SELECT id, name FROM countries")

            countries = self.cursor.fetchall()

            print("\nСтраны:")

            for country in countries:
                print(f"ID: {country[0]}, {country[1]}")

            country_id = int(input("ID страны: "))

            self.cursor.execute(
                "INSERT INTO cities (name, country_id) VALUES (%s, %s) ON CONFLICT DO NOTHING",
                (name, country_id)
            )
            self.DB_CONNECTION.commit()

            print(f"Город '{name}' добавлен!")

        except Exception as e:

            print(f"Ошибка: {e}")
            self.DB_CONNECTION.rollback()

    def add_travel(self):

        try:

            self.cursor.execute("SELECT id, name FROM people")
            people = self.cursor.fetchall()

            print("\nЛюди:")

            for person in people:
                print(f"ID: {person[0]}, {person[1]}")

            person_id = int(input("ID человека: "))

            self.cursor.execute("SELECT id, name FROM countries")

            countries = self.cursor.fetchall()

            print("\nСтраны:")

            for country in countries:
                print(f"ID: {country[0]}, {country[1]}")

            country_id = int(input("ID страны: "))

            self.cursor.execute(
                "INSERT INTO travels (person_id, country_id) VALUES (%s, %s) ON CONFLICT DO NOTHING",
                (person_id, country_id)
            )
            self.DB_CONNECTION.commit()
            print("Путешествие добавлено!")

        except Exception as e:
            print(f"Ошибка: {e}")
            self.DB_CONNECTION.rollback()

    def add_visited_cities(self):

        try:

            self.cursor.execute("""
                SELECT t.id, p.name, c.name 
                FROM travels t
                JOIN people p ON t.person_id = p.id
                JOIN countries c ON t.country_id = c.id
            """)

            travels = self.cursor.fetchall()

            print("\nПутешествия:")

            for travel in travels:
                print(f"ID: {travel[0]}, {travel[1]} -> {travel[2]}")

            travel_id = int(input("ID путешествия: "))

            self.cursor.execute("""
                SELECT city.id, city.name 
                FROM cities city
                JOIN travels t ON t.id = %s
                JOIN countries c ON city.country_id = c.id
                WHERE t.country_id = c.id
            """, (travel_id,))

            cities = self.cursor.fetchall()

            print("\nГорода для посещения:")

            for city in cities:
                print(f"ID: {city[0]}, {city[1]}")

            city_id = int(input("ID города: "))

            self.cursor.execute(
                "INSERT INTO visited_cities (travel_id, city_id) VALUES (%s, %s) ON CONFLICT DO NOTHING",
                (travel_id, city_id)
            )
            self.DB_CONNECTION.commit()

            print("Город добавлен к посещенным!")

        except Exception as e:

            print(f"Ошибка: {e}")

            self.DB_CONNECTION.rollback()

    def inner_join_people_travels(self):

        try:
            query = """
                SELECT p.name, c.name as country
                FROM travels t
                INNER JOIN people p ON t.person_id = p.id
                INNER JOIN countries c ON t.country_id = c.id
                ORDER BY p.name
            """
            self.cursor.execute(query)

            results = self.cursor.fetchall()

            print("\nЛЮДИ И ИХ ПУТЕШЕСТВИЯ (INNER JOIN):")

            for row in results:
                print(f"  {row[0]} → {row[1]}")

        except Exception as e:
            print(f"Ошибка: {e}")

    def left_join_countries_cities(self):

        try:
            query = """
                SELECT c.name as country, 
                       STRING_AGG(city.name, ', ') as cities
                FROM countries c
                LEFT JOIN cities city ON c.id = city.country_id
                GROUP BY c.id, c.name
                ORDER BY c.name
            """
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            print("\nСТРАНЫ И ИХ ГОРОДА (LEFT JOIN):")

            for row in results:
                cities = row[1] if row[1] else "нет городов"

                print(f"  {row[0]}: {cities}")

        except Exception as e:
            print(f"Ошибка: {e}")

    def right_join_travels_cities(self):

        try:
            query = """
                SELECT p.name as person, c.name as country,
                       STRING_AGG(city.name, ', ') as visited_cities
                FROM visited_cities vc
                RIGHT JOIN travels t ON vc.travel_id = t.id
                JOIN people p ON t.person_id = p.id
                JOIN countries c ON t.country_id = c.id
                LEFT JOIN cities city ON vc.city_id = city.id
                GROUP BY p.name, c.name, t.id
                ORDER BY p.name
            """
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            print("\nПУТЕШЕСТВИЯ И ПОСЕЩЕННЫЕ ГОРОДА (RIGHT JOIN):")
            for row in results:
                cities = row[2] if row[2] else "не посещал города"
                print(f"  {row[0]} в {row[1]} посетил(а): {cities}")

        except Exception as e:
            print(f"Ошибка: {e}")

    def __del__(self):

        if hasattr(self, 'DB_CONNECTION'):
            self.DB_CONNECTION.close()


def main():
    db = DBTourism()

    while True:
        print("\n")
        print("ТУРИЗМ")
        print("\n")
        print("1. Добавить человека")
        print("2. Добавить страну")
        print("3. Добавить город")
        print("4. Добавить путешествие")
        print("5. Добавить города в путешествие")
        print("6. Люди и путешествия (INNER JOIN)")
        print("7. Страны и города (LEFT JOIN)")
        print("8. Путешествия и города (RIGHT JOIN)")
        print("0. Выход")
        print("-" * 50)

        choice = input("Выберите действие (0-8): ")

        if choice == '0':
            print("Вы вышли из программы 'ТУРИЗМ'")
            break
        elif choice == '1':
            db.add_person()

        elif choice == '2':
            db.add_country()

        elif choice == '3':
            db.add_city()

        elif choice == '4':
            db.add_travel()

        elif choice == '5':
            db.add_visited_cities()

        elif choice == '6':
            db.inner_join_people_travels()

        elif choice == '7':
            db.left_join_countries_cities()

        elif choice == '8':
            db.right_join_travels_cities()

        else:
            print("Неверный ввод!")


if __name__ == "__main__":
    main()