"""
Pagination utilities for handling large datasets.
"""
from typing import List, Any, Dict


def paginate(items: List[Any], page: int, per_page: int = 10) -> Dict[str, Any]:
    """
    Paginate a list of items.
    
    Args:
        items: List of items to paginate
        page: Page number (1-indexed)
        per_page: Number of items per page
        
    Returns:
        Dictionary containing:
        - 'items': List of items for the current page
        - 'page': Current page number
        - 'per_page': Items per page
        - 'total_items': Total number of items
        - 'total_pages': Total number of pages
        - 'has_next': Whether there's a next page
        - 'has_prev': Whether there's a previous page
    """
    if not items:
        return {
            'items': [],
            'page': 1,
            'per_page': per_page,
            'total_items': 0,
            'total_pages': 0,
            'has_next': False,
            'has_prev': False
        }
    
    total_items = len(items)
    
    # FIX #2: OFF-BY-ONE ERROR - FIXED
    # Use ceiling division to correctly calculate total pages
    # This handles both divisible and non-divisible cases correctly:
    #   - 20 items / 10 per_page = 2 pages (not 3)
    #   - 25 items / 10 per_page = 3 pages
    #   - 10 items / 10 per_page = 1 page (not 2)
    # Formula: ceil(a/b) = (a + b - 1) // b  OR  -(-a // b)
    total_pages = (total_items + per_page - 1) // per_page
    
    # Ensure page is within valid bounds
    page = max(1, min(page, total_pages))
    
    # Calculate start and end indices
    # Python slicing handles out-of-bounds gracefully, so this is safe
    start_index = (page - 1) * per_page
    end_index = start_index + per_page
    
    # Slice the items for the current page
    page_items = items[start_index:end_index]
    
    return {
        'items': page_items,
        'page': page,
        'per_page': per_page,
        'total_items': total_items,
        'total_pages': total_pages,
        'has_next': page < total_pages,
        'has_prev': page > 1
    }


def get_page_range(current_page: int, total_pages: int, window: int = 5) -> List[int]:
    """
    Get a range of page numbers to display in pagination UI.
    
    Args:
        current_page: The current page number
        total_pages: Total number of pages
        window: Number of pages to show around current page
        
    Returns:
        List of page numbers to display
    """
    if total_pages <= window:
        return list(range(1, total_pages + 1))
    
    half_window = window // 2
    start = max(1, current_page - half_window)
    end = min(total_pages, current_page + half_window)
    
    # Adjust if we're at the edges
    if start == 1:
        end = min(total_pages, window)
    elif end == total_pages:
        start = max(1, total_pages - window + 1)
    
    return list(range(start, end + 1))
