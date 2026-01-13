"""Tests for analytics module - demonstrates O(n²) performance issue."""
import unittest
import time
from src.analytics import (
    find_duplicate_emails,
    calculate_user_activity_score,
    get_top_categories
)


class TestFindDuplicateEmailsPerformance(unittest.TestCase):
    """Tests demonstrating the O(n²) performance bug."""
    
    def test_small_dataset(self):
        """Test with small dataset - works fine."""
        users = [
            {'email': 'a@test.com'},
            {'email': 'b@test.com'},
            {'email': 'a@test.com'},  # duplicate
            {'email': 'c@test.com'},
        ]
        
        result = find_duplicate_emails(users)
        self.assertEqual(result, ['a@test.com'])
    
    def test_performance_comparison(self):
        """
        DEMONSTRATES BUG #3: O(n²) Performance Issue
        
        The current implementation uses nested loops, making it O(n²).
        For large datasets, this is extremely slow.
        
        With 5000 users:
        - O(n²) does ~12,500,000 comparisons
        - O(n) does ~5,000 operations
        
        This test demonstrates the performance difference.
        """
        # Generate test data with some duplicates
        n = 2000
        users = []
        for i in range(n):
            # Add some duplicates (every 100th email is a duplicate)
            if i % 100 == 0 and i > 0:
                email = f"duplicate_{i // 100}@test.com"
            else:
                email = f"user_{i}@test.com"
            users.append({'email': email})
        
        # Add explicit duplicates
        users.append({'email': 'duplicate_1@test.com'})
        users.append({'email': 'duplicate_2@test.com'})
        
        print(f"\n[PERFORMANCE TEST] Dataset size: {len(users)} users")
        
        # Time the current O(n²) implementation
        start_time = time.time()
        result = find_duplicate_emails(users)
        elapsed = time.time() - start_time
        
        print(f"[BUG DEMO] Current O(n²) implementation took: {elapsed:.4f} seconds")
        print(f"[BUG DEMO] Found {len(result)} duplicate emails")
        print(f"[BUG DEMO] For reference, O(n) implementation would be ~100x faster")
        
        # This is slow! With a properly optimized O(n) solution,
        # this should complete in milliseconds, not seconds
        self.assertTrue(len(result) > 0, "Should find duplicates")
    
    def test_multiple_duplicates(self):
        """Test finding multiple different duplicate emails."""
        users = [
            {'email': 'a@test.com'},
            {'email': 'b@test.com'},
            {'email': 'a@test.com'},
            {'email': 'b@test.com'},
            {'email': 'c@test.com'},
        ]
        
        result = find_duplicate_emails(users)
        self.assertEqual(sorted(result), ['a@test.com', 'b@test.com'])
    
    def test_no_duplicates(self):
        """Test when there are no duplicates."""
        users = [
            {'email': 'a@test.com'},
            {'email': 'b@test.com'},
            {'email': 'c@test.com'},
        ]
        
        result = find_duplicate_emails(users)
        self.assertEqual(result, [])


class TestActivityScore(unittest.TestCase):
    """Test activity score calculation."""
    
    def test_single_user_activities(self):
        """Test score calculation for a single user."""
        activities = [
            {'user_id': 'user1', 'action_type': 'login'},      # 1 point
            {'user_id': 'user1', 'action_type': 'view_page'},  # 2 points
            {'user_id': 'user1', 'action_type': 'purchase'},   # 10 points
        ]
        
        scores = calculate_user_activity_score(activities)
        self.assertEqual(scores['user1'], 13)
    
    def test_multiple_users(self):
        """Test score calculation for multiple users."""
        activities = [
            {'user_id': 'user1', 'action_type': 'login'},
            {'user_id': 'user2', 'action_type': 'purchase'},
            {'user_id': 'user1', 'action_type': 'comment'},
        ]
        
        scores = calculate_user_activity_score(activities)
        self.assertEqual(scores['user1'], 4)  # 1 + 3
        self.assertEqual(scores['user2'], 10)
    
    def test_unknown_action_type(self):
        """Test handling of unknown action types."""
        activities = [
            {'user_id': 'user1', 'action_type': 'unknown_action'},
        ]
        
        scores = calculate_user_activity_score(activities)
        self.assertEqual(scores['user1'], 0)


class TestTopCategories(unittest.TestCase):
    """Test top categories calculation."""
    
    def test_top_categories(self):
        """Test getting top categories."""
        products = [
            {'category': 'Electronics'},
            {'category': 'Electronics'},
            {'category': 'Books'},
            {'category': 'Electronics'},
            {'category': 'Books'},
            {'category': 'Clothing'},
        ]
        
        result = get_top_categories(products, n=2)
        self.assertEqual(result[0], ('Electronics', 3))
        self.assertEqual(result[1], ('Books', 2))


if __name__ == '__main__':
    unittest.main()
