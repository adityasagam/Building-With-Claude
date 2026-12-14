def greeting():
    print("Hi There!")


def calculate_pi(digits=5):
    """
    Calculate the value of pi using the Bailey–Borwein–Plouffe formula.
    
    Args:
        digits: Number of decimal places to calculate (default: 5)
    
    Returns:
        float: Value of pi rounded to the specified number of decimal places
    """
    from decimal import Decimal, getcontext
    
    # Set precision higher than needed to ensure accuracy
    getcontext().prec = digits + 10
    
    # Using Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    # This converges quickly and is suitable for our purpose
    
    def arctan(x, num_terms):
        """Calculate arctan(x) using Taylor series"""
        x = Decimal(x)
        power = x
        result = power
        for n in range(1, num_terms):
            power *= -x * x
            result += power / (2 * n + 1)
        return result
    
    # Calculate number of terms needed for desired precision
    num_terms = digits + 10
    
    # Apply Machin's formula
    pi = 4 * (4 * arctan(Decimal(1)/Decimal(5), num_terms) - arctan(Decimal(1)/Decimal(239), num_terms))
    
    # Round to desired number of decimal places
    pi_rounded = round(float(pi), digits)
    
    return pi_rounded