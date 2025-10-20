from . import calculation as calc
from . import compatible as compat


def validate(cpf_number):
    """This function validates a CPF number.

    This function uses calculation package to calculate both digits
    and then validates the number.

    :param cpf_number: a CPF number to be validated.  Only numbers.
    :type cpf_number: string
    :return: Bool -- True for a valid number, False otherwise.

    """
    # Check if the input has exactly 11 digits
    if not cpf_number or len(cpf_number) != 11:
        return False
    
    # Check if all characters are digits
    if not cpf_number.isdigit():
        return False
    
    # Check for known invalid CPFs (all same digits)
    if cpf_number == cpf_number[0] * 11:
        return False
    
    # Extract the first 9 digits and the check digits
    base_digits = cpf_number[:9]
    provided_check_digits = cpf_number[9:]
    
    # Calculate the first check digit
    first_digit = calc.calculate_first_digit(base_digits)
    
    # Calculate the second check digit
    second_digit = calc.calculate_second_digit(base_digits + str(first_digit))
    
    # Compare calculated digits with provided ones
    calculated_check_digits = str(first_digit) + str(second_digit)
    
    return calculated_check_digits == provided_check_digits
