"""
Analytics module for processing user activity data.
"""
from typing import List, Dict, Tuple
from collections import Counter


def find_duplicate_emails(users: List[Dict]) -> List[str]:
    """
    Find email addresses that appear more than once in the user list.
    
    FIX #3: PERFORMANCE ISSUE - FIXED (O(n) Algorithm)
    Changed from O(n²) nested loops to O(n) hash map approach using Counter.
    
    Performance comparison for 10,000 users:
    - Old O(n²): ~50,000,000 comparisons, several seconds
    - New O(n): ~10,000 operations, milliseconds
    
    Args:
        users: List of user dictionaries with 'email' field
        
    Returns:
        List of duplicate email addresses
    """
    # O(n) solution using Counter (hash map)
    # Single pass to count all emails, then filter for duplicates
    email_counts = Counter(user.get('email') for user in users)
    
    # Return emails that appear more than once
    return [email for email, count in email_counts.items() if count > 1]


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
