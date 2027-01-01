def is_armstrong_number(number):
    number_digits = [int(digit) for digit in str(number)]
    no_of_digits = len(number_digits)
    armstrong_number = sum(number_digits[i] ** no_of_digits for i in range(no_of_digits))
    if number == armstrong_number:
        return True
    else: 
        return False
        
    pass
