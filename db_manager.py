import sqlite3



class DB_Manager:
    def __init__(self):
        self.db_name = "breachbank.db"
        self.connection = self.get_connection()
        
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                password TEXT NOT NULL,
                balance NUMERIC NOT NULL DEFAULT 0
            )
        ''')
        
        self.connection.commit()
        self.connection.close()


    def get_connection(self):
        return sqlite3.connect(self.db_name)
    

    def is_username_exist(self, username):
        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"SELECT username FROM accounts WHERE username='{username}';"
        user_found = cursor.execute(query).fetchone()

        self.connection.close()
        
        if user_found is not None:
            return True

        return False
    

    def create_user(self, username, password):
        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"INSERT INTO accounts (username, password) VALUES ('{username}', '{password}');"
        cursor.execute(query)
        
        self.connection.commit()
        self.connection.close()
        return True
    

    def is_user_exist(self, username, password):
        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"SELECT * FROM accounts WHERE username='{username}' AND password='{password}';"
        user_found = cursor.execute(query).fetchone()
        
        self.connection.close()

        if user_found is None:
            return False

        return True


    def get_balance(self, username):
        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"SELECT balance FROM accounts WHERE username='{username}';"
        user_balance = cursor.execute(query).fetchone()["balance"]
        
        self.connection.close()
        return user_balance
    

    def deposit(self, username, amount):
        if amount <= 0:
            return False
        
        user_balance = self.get_balance(username)

        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"UPDATE accounts SET balance={user_balance + amount} WHERE username='{username}';"
        cursor.execute(query)
        
        self.connection.commit()
        self.connection.close()
        return True
    
    
    def withdraw(self, username, amount):
        if amount <= 0:
            return False
        
        user_balance = self.get_balance(username)
        if user_balance <= amount:
            return False
        
        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"UPDATE accounts SET balance={user_balance - amount} WHERE username='{username}';"
        cursor.execute(query)
        
        self.connection.commit()
        self.connection.close()
        return True
    

    def send_money(self, from_username, amount, to_username):
        if amount <= 0:
            return False
        
        from_balance = self.get_balance(from_username)
        if from_balance <= amount:
            return False
        
        to_balance = self.get_balance(to_username)

        self.connection = self.get_connection()
        self.connection.row_factory = sqlite3.Row
        
        cursor = self.connection.cursor()
        query = f"UPDATE accounts SET balance={to_balance + amount} WHERE username='{to_username}';"
        cursor.execute(query)
        query = f"UPDATE accounts SET balance={from_balance - amount} WHERE username='{from_username}';"
        cursor.execute(query)

        self.connection.commit()
        self.connection.close()
        return True



db = DB_Manager()