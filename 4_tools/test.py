"""
Test suite for main.py functions
"""

from main import greeting, calculate_pi


def test_greeting():
    """Test the greeting function"""
    print("Testing greeting()...")
    greeting()
    print("✓ greeting() test passed\n")


def test_calculate_pi():
    """Test the calculate_pi function"""
    print("Testing calculate_pi()...")
    
    # Test default (5 digits)
    pi_5 = calculate_pi()
    print(f"Pi to 5 decimal places: {pi_5}")
    assert pi_5 == 3.14159, f"Expected 3.14159, got {pi_5}"
    print("✓ calculate_pi() with 5 digits test passed")
    
    # Test with 10 digits
    pi_10 = calculate_pi(10)
    print(f"Pi to 10 decimal places: {pi_10}")
    assert pi_10 == 3.1415926536, f"Expected 3.1415926536, got {pi_10}"
    print("✓ calculate_pi() with 10 digits test passed")
    
    # Test with 3 digits
    pi_3 = calculate_pi(3)
    print(f"Pi to 3 decimal places: {pi_3}")
    assert pi_3 == 3.142, f"Expected 3.142, got {pi_3}"
    print("✓ calculate_pi() with 3 digits test passed\n")


def test_pi_known_values():
    """Test pi against known values"""
    print("Testing calculate_pi() against known values...")
    
    test_cases = [
        (1, 3.1),
        (2, 3.14),
        (5, 3.14159),
        (8, 3.14159265),
    ]
    
    for digits, expected in test_cases:
        result = calculate_pi(digits)
        print(f"Pi to {digits} digits: {result} (expected: {expected})")
        assert result == expected, f"Expected {expected}, got {result}"
    
    print("✓ All known value tests passed\n")


if __name__ == "__main__":
    print("=" * 50)
    print("Running tests for main.py")
    print("=" * 50 + "\n")
    
    test_greeting()
    test_calculate_pi()
    test_pi_known_values()
    
    print("=" * 50)
    print("All tests passed! ✓")
    print("=" * 50)
