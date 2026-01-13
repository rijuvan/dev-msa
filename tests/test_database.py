"""Tests for the database module - demonstrates SQL injection vulnerability."""
import unittest
from src.database import Database


class TestDatabaseSecurity(unittest.TestCase):
    """Test database security vulnerabilities."""
    
    def setUp(self):
        """Set up test database."""
        self.db = Database(":memory:")
        # Create some test users
        self.db.create_user("alice", "alice@example.com", "hash123")
        self.db.create_user("bob", "bob@example.com", "hash456")
        self.db.create_user("admin", "admin@example.com", "hash789")
    
    def tearDown(self):
        """Clean up test database."""
        self.db.close()
    
    def test_normal_query(self):
        """Test normal username lookup works."""
        user = self.db.get_user_by_username("alice")
        self.assertIsNotNone(user)
        self.assertEqual(user['username'], "alice")
        self.assertEqual(user['email'], "alice@example.com")
    
    def test_user_not_found(self):
        """Test lookup for non-existent user."""
        user = self.db.get_user_by_username("nonexistent")
        self.assertIsNone(user)
    
    def test_sql_injection_prevented(self):
        """
        VERIFIES FIX #1: SQL Injection Vulnerability - FIXED
        
        Previously, malicious input "' OR '1'='1" would change the query to:
            SELECT * FROM users WHERE username = '' OR '1'='1'
        
        This would return all users due to the always-true condition.
        
        With parameterized queries, the input is properly escaped and treated
        as a literal string, not SQL code. The query safely looks for a user
        with the literal username "' OR '1'='1" (which doesn't exist).
        """
        # This malicious input would exploit a SQL injection vulnerability
        malicious_username = "' OR '1'='1"
        
        # With parameterized queries, this correctly returns None
        result = self.db.get_user_by_username(malicious_username)
        
        # FIXED: Parameterized queries prevent SQL injection
        self.assertIsNone(result, "SQL injection attempt should return None")
        print(f"\n[FIX VERIFIED] SQL Injection prevented - returned: {result}")


class TestDatabaseBasic(unittest.TestCase):
    """Basic database functionality tests."""
    
    def setUp(self):
        self.db = Database(":memory:")
    
    def tearDown(self):
        self.db.close()
    
    def test_create_user(self):
        """Test user creation."""
        user_id = self.db.create_user("test", "test@example.com", "hash")
        self.assertIsNotNone(user_id)
        self.assertGreater(user_id, 0)
    
    def test_get_all_users(self):
        """Test retrieving all users."""
        self.db.create_user("user1", "user1@example.com", "hash1")
        self.db.create_user("user2", "user2@example.com", "hash2")
        
        users = self.db.get_all_users()
        self.assertEqual(len(users), 2)


if __name__ == '__main__':
    unittest.main()
