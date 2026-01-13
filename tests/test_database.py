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
    
    def test_sql_injection_vulnerability(self):
        """
        DEMONSTRATES BUG #1: SQL Injection Vulnerability
        
        This test shows how an attacker could exploit the vulnerability
        to bypass authentication or access unauthorized data.
        
        The malicious input "' OR '1'='1" changes the query from:
            SELECT * FROM users WHERE username = 'legitimate_user'
        To:
            SELECT * FROM users WHERE username = '' OR '1'='1'
        
        This condition is always true, returning all users!
        """
        # This malicious input exploits the SQL injection vulnerability
        malicious_username = "' OR '1'='1"
        
        # Due to the vulnerability, this returns the first user (alice)
        # instead of None as it should
        result = self.db.get_user_by_username(malicious_username)
        
        # BUG: This should be None, but due to SQL injection it returns a user
        # When the bug is fixed, this test will need to be updated
        print(f"\n[BUG DEMO] SQL Injection result: {result}")
        print("[BUG DEMO] Expected: None (user not found)")
        print("[BUG DEMO] Actual: Returns first user due to SQL injection!")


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
