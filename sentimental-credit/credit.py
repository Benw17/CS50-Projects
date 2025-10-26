from cs50 import get_string
import re


def main():

    string_input = get_string("Card Number: ")

    if (check_if_valid(string_input) == False) or (luhns_algorithm(string_input) == False):
        print("INVALID")
        exit()

    issuer = card_issuer(string_input)
    print(f"{issuer}")


def luhns_algorithm(cardnum):

    length = len(cardnum)
    int_list = [int(cardnum) for cardnum in str(cardnum)]
    i = length - 2
    j = length - 1
    value = temp = 0

    while i >= 0:
        temp = int_list[i] * 2
        if temp > 9:
            temp -= 9
        value += temp
        i -= 2

    while j >= 0:
        value += int_list[j]
        j -= 2

    if value % 10 == 0:
        return True
    else:
        return False


def check_if_valid(card_number):

    length = len(card_number)
    if length < 13 or length > 16:
        return False

    check = re.search("[a-zA-Z]", card_number)
    if check != None:
        return False

    else:
        return True


def card_issuer(cardnum):

    cci = "INVALID"
    if re.match("34", cardnum) or re.match("37", cardnum):
        cci = "AMEX"

    if re.match("[5-5][1-5]", cardnum):
        cci = "MASTERCARD"

    if re.match("4", cardnum):
        cci = "VISA"

    return cci


main()
