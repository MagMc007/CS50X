from cs50 import get_int

def checkSum(number):
    second_to_last = False

    sum_of_half = 0
    sum_of_other_half = 0

    for i in number[::-1]:
        if second_to_last:
            second_to_last = False
            if int(i) > 4:
                m = int(i) - 5
                sum_of_half += (1 + m*2)

            else:
                sum_of_half += (2*int(i))

        else:
            second_to_last = True
            sum_of_other_half += int(i)

    return (sum_of_half + sum_of_other_half)%10 == 0



def main():
    number = str(get_int("Number: "))
    if checkSum(number):
        digits = len(number)
        match digits:
            case 15 if number[:2] in ["34", "37"]:
                print("AMEX")
            case 16 if number[:2] in ["51", "52", "53", "54", "55"]:
                print("MASTERCARD")
            case 16 if number[0] == "4":
                print("VISA")
            case 13 if number[0] == "4":
                print("VISA")
            case _:
                print("INVALID")
    else:
        print("INVALID")


main()
