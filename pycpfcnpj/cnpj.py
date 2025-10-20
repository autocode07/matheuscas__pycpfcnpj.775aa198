from . import calculation as calc
from . import compatible as compat


def validate(cnpj_number):
    """This function validates a CNPJ number.

    This function uses calculation package to calculate both digits
    and then validates the number.

    :param cnpj_number: a CNPJ number to be validated.  Only numbers.
    :type cnpj_number: string
    :return: Bool -- True for a valid number, False otherwise.

    """
    # Check if the input is compatible (proper format, length, etc.)
    if not compat.is_valid(cnpj_number, length=14):
        return False
    
    # Calculate the verification digits
    first_digit = calc.calculate_first_digit(cnpj_number)
    second_digit = calc.calculate_second_digit(cnpj_number)
    
    # Compare calculated digits with the provided digits
    return (cnpj_number[12] == str(first_digit) and 
            cnpj_number[13] == str(second_digit))
