"""Tests for the pagination module - demonstrates off-by-one error."""
import unittest
from src.pagination import paginate, get_page_range


class TestPaginationBug(unittest.TestCase):
    """Tests demonstrating the off-by-one pagination bug."""
    
    def test_pagination_exactly_divisible(self):
        """
        DEMONSTRATES BUG #2: Off-by-one Error in Pagination
        
        When items are exactly divisible by per_page, the total_pages
        calculation is wrong.
        
        Example: 20 items with 10 per page should give exactly 2 pages.
        Bug: (20 // 10) + 1 = 3 pages (WRONG!)
        Fix: Use ceiling division: -(-20 // 10) = 2 or math.ceil(20 / 10) = 2
        """
        items = list(range(1, 21))  # 20 items
        result = paginate(items, page=1, per_page=10)
        
        print(f"\n[BUG DEMO] Items: {len(items)}, Per page: 10")
        print(f"[BUG DEMO] Calculated total_pages: {result['total_pages']}")
        print(f"[BUG DEMO] Expected total_pages: 2")
        print(f"[BUG DEMO] Bug causes extra empty page!")
        
        # This assertion fails due to the bug
        # Expected: 2 pages, Actual: 3 pages (due to +1 always being added)
        self.assertEqual(result['total_pages'], 2, 
                        "20 items / 10 per_page should equal exactly 2 pages")
    
    def test_pagination_not_divisible(self):
        """Test pagination when items don't divide evenly."""
        items = list(range(1, 26))  # 25 items
        result = paginate(items, page=1, per_page=10)
        
        # This also has a bug: 25 // 10 + 1 = 3, but should be 3 (correct by accident)
        # ceil(25 / 10) = 3
        print(f"\n[INFO] Items: {len(items)}, Per page: 10")
        print(f"[INFO] Calculated total_pages: {result['total_pages']}")
        print(f"[INFO] Expected: 3 (coincidentally correct with buggy code)")
        
        self.assertEqual(result['total_pages'], 3)
    
    def test_pagination_single_full_page(self):
        """Test with exactly one full page of items."""
        items = list(range(1, 11))  # 10 items
        result = paginate(items, page=1, per_page=10)
        
        print(f"\n[BUG DEMO] Items: {len(items)}, Per page: 10")
        print(f"[BUG DEMO] Calculated total_pages: {result['total_pages']}")
        print(f"[BUG DEMO] Expected total_pages: 1")
        
        # BUG: 10 // 10 + 1 = 2, but should be 1
        self.assertEqual(result['total_pages'], 1,
                        "10 items / 10 per_page should equal exactly 1 page")
    
    def test_has_next_with_bug(self):
        """Test has_next flag affected by the bug."""
        items = list(range(1, 11))  # 10 items, exactly 1 page
        result = paginate(items, page=1, per_page=10)
        
        print(f"\n[BUG DEMO] has_next: {result['has_next']}")
        print(f"[BUG DEMO] Expected: False (no next page)")
        print(f"[BUG DEMO] Bug causes has_next=True because it thinks there are 2 pages")
        
        # BUG: has_next is True because total_pages is wrongly calculated as 2
        self.assertFalse(result['has_next'],
                        "Single page of exactly per_page items should not have next")


class TestPaginationBasic(unittest.TestCase):
    """Basic pagination tests."""
    
    def test_empty_list(self):
        """Test pagination with empty list."""
        result = paginate([], page=1, per_page=10)
        self.assertEqual(result['items'], [])
        self.assertEqual(result['total_items'], 0)
        self.assertEqual(result['total_pages'], 0)
    
    def test_page_items_content(self):
        """Test that correct items are returned for each page."""
        items = list(range(1, 26))  # 1-25
        
        page1 = paginate(items, page=1, per_page=10)
        self.assertEqual(page1['items'], list(range(1, 11)))
        
        page2 = paginate(items, page=2, per_page=10)
        self.assertEqual(page2['items'], list(range(11, 21)))
        
        page3 = paginate(items, page=3, per_page=10)
        self.assertEqual(page3['items'], list(range(21, 26)))


class TestGetPageRange(unittest.TestCase):
    """Test page range generation."""
    
    def test_small_total_pages(self):
        """Test when total pages is less than window."""
        result = get_page_range(1, 3, window=5)
        self.assertEqual(result, [1, 2, 3])
    
    def test_at_beginning(self):
        """Test page range when at beginning."""
        result = get_page_range(1, 10, window=5)
        self.assertEqual(result, [1, 2, 3, 4, 5])
    
    def test_in_middle(self):
        """Test page range when in middle."""
        result = get_page_range(5, 10, window=5)
        self.assertEqual(result, [3, 4, 5, 6, 7])


if __name__ == '__main__':
    unittest.main()
