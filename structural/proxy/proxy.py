# Паттерн Прокси (Proxy)

class RealDatabase:
    def __init__(self):
        print("Creating connection to real database...")

    def connect(self):
        return "Connected to MySQL"

    def execute_query(self, query):
        return f"Executed query: '{query}'"

class DatabaseProxy:
    def __init__(self):
        self._real_database = None

    def connect(self):
        if not self._real_database:
            self._real_database = RealDatabase()
        return self._real_database.connect()

    def execute_query(self, query):
        if not self._real_database:
            self.connect()
        return self._real_database.execute_query(query)

if __name__ == "__main__":
    db_proxy = DatabaseProxy()
    print("First call:")
    print(f"  {db_proxy.connect()}")
    print("Second call:")
    print(f"  {db_proxy.execute_query('SELECT * FROM users')}")
