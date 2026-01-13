"""
Analytics module for processing user activity data.
"""
from typing import List, Dict, Tuple
from collections import Counter


def find_duplicate_emails(users: List[Dict]) -> List[str]:
    """
    Find email addresses that appear more than once in the user list.
    
    BUG #3: PERFORMANCE ISSUE - O(n²) Algorithm
    This implementation uses nested loops to compare each user with every
    other user, resulting in O(n²) time complexity. For a list of 10,000
    users, this means ~100,000,000 comparisons!
    
    A better approach would use a hash map (Counter/dict) for O(n) complexity.
    
    Args:
        users: List of user dictionaries with 'email' field
        
    Returns:
        List of duplicate email addresses
    """
    duplicates = []
    n = len(users)
    
    # O(n²) nested loop - very inefficient for large datasets
    for i in range(n):
        for j in range(i + 1, n):
            if users[i].get('email') == users[j].get('email'):
                email = users[i].get('email')
                if email not in duplicates:
                    duplicates.append(email)
    
    return duplicates


def calculate_user_activity_score(activities: List[Dict]) -> Dict[str, int]:
    """
    Calculate activity scores for each user based on their activities.
    
    Args:
        activities: List of activity records with 'user_id' and 'action_type'
        
    Returns:
        Dictionary mapping user_id to their total activity score
    """
    # Points for different action types
    action_points = {
        'login': 1,
        'view_page': 2,
        'create_post': 5,
        'comment': 3,
        'share': 4,
        'purchase': 10
    }
    
    scores = {}
    for activity in activities:
        user_id = activity.get('user_id')
        action_type = activity.get('action_type')
        points = action_points.get(action_type, 0)
        
        if user_id in scores:
            scores[user_id] += points
        else:
            scores[user_id] = points
    
    return scores


def get_top_categories(products: List[Dict], n: int = 5) -> List[Tuple[str, int]]:
    """
    Get the top N product categories by count.
    
    Args:
        products: List of product dictionaries with 'category' field
        n: Number of top categories to return
        
    Returns:
        List of tuples (category_name, count) sorted by count descending
    """
    category_counts = Counter(p.get('category', 'Unknown') for p in products)
    return category_counts.most_common(n)


def merge_user_profiles(primary: Dict, secondary: Dict) -> Dict:
    """
    Merge two user profiles, preferring primary values when both exist.
    
    Args:
        primary: Primary user profile
        secondary: Secondary user profile
        
    Returns:
        Merged user profile
    """
    merged = secondary.copy()
    for key, value in primary.items():
        if value is not None:
            merged[key] = value
    return merged
