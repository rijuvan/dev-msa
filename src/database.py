"""
Database module for user management system.
Handles database connections and queries.
"""
import sqlite3
from typing import Optional, List, Dict, Any


class Database:
    """Database handler for user management."""
    
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self._initialize_tables()
    
    def _initialize_tables(self):
        """Create necessary tables if they don't exist."""
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                category TEXT NOT NULL
            )
        """)
        self.connection.commit()
    
    # BUG #1: SQL INJECTION VULNERABILITY
    # User input is directly concatenated into the SQL query
    # This allows attackers to execute arbitrary SQL commands
    def get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a user by their username.
        
        WARNING: This method has a critical security vulnerability!
        """
        cursor = self.connection.cursor()
        # VULNERABLE: String concatenation allows SQL injection
        query = "SELECT * FROM users WHERE username = '" + username + "'"
        cursor.execute(query)
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    
    def create_user(self, username: str, email: str, password_hash: str) -> int:
        """Create a new user and return their ID."""
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash)
        )
        self.connection.commit()
        return cursor.lastrowid
    
    def get_all_users(self) -> List[Dict[str, Any]]:
        """Retrieve all users from the database."""
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM users")
        return [dict(row) for row in cursor.fetchall()]
    
    def add_product(self, name: str, price: float, category: str) -> int:
        """Add a product to the database."""
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO products (name, price, category) VALUES (?, ?, ?)",
            (name, price, category)
        )
        self.connection.commit()
        return cursor.lastrowid
    
    def get_products(self) -> List[Dict[str, Any]]:
        """Get all products."""
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM products")
        return [dict(row) for row in cursor.fetchall()]
    
    def close(self):
        """Close the database connection."""
        self.connection.close()
