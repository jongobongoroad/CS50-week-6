import cs50


def main():
    card_n = cs50.get_string("Number: ")  # get card number as a string
    print(card_circuit(card_n)) if checksum(card_n) else print(
        "INVALID")  # print invalid or correct circuit based on checksum


def checksum(card_n):
    sum = 0  # checksum value to test against
    digits = len(card_n)  # number of digits in the card
    for d in range(digits):  # iterate from 0 to number of digits in the card -1
        last_d = digits - d - 1  # iterator from last digits from the right
        if d % 2 == 1:  # for every second digits (odd index) from the right
            number = int(card_n[last_d]) * 2  # double the value as per the algorithm
            if number > 9:  # if greater than 9 then the number has double digits
                # then it's safe to assume there are only 2 digits after doubling since the greatest value could be 9 * 2 = 18
                sum += int(str(number)[0]) + int(str(number)[1])
            else:  # otherwise it's a number in the single digit
                sum += number  # so it can be added as it is
        else:  # for every first digits (even index) from the right
            sum += int(card_n[last_d])  # just add it to the sum as per the algorithm
    return sum % 10 == 0  # if the modulo or last digit is 0 the card is valid and true is returned


def card_circuit(card_n):
    one_digit = int(card_n[0])  # get the first digit for visa circuit
    two_digits = int(card_n[0] + card_n[1])  # get the first two digits for other circuits
    length = len(card_n)  # number of digits in the card
    if length == 15 and (two_digits == 34 or two_digits == 37):  # check conditions for amex
        return "AMEX"
    # check conditions for mastercard
    elif length == 16 and (two_digits == 51 or two_digits == 52 or two_digits == 53 or two_digits == 54 or two_digits == 55):
        return "MASTERCARD"
    elif (length == 13 or length == 16) and one_digit == 4:  # check conditions for visa
        return "VISA"
    else:  # failsafe for unsupported formats
        return "INVALID"


main()  # run the program
