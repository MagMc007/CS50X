#include <stdio.h>
#include <cs50.h>

int main(void)
{
    credit_card = get_int("Number: ");


    bool check_sum = false, legit = false;





    if (check_sum && (digit ==  )
}

bool validate_card(int credit_card)
{
    int sum1 = 0, sum2 = 0, num, all, counter = 1, digits = 0;

    while (credit_card > 0)
    {
        digit += 1
        num = credit_card % 10;
        credit_card = credit_card / 10;

        if (counter)
        {
            counter = 0
            sum1 += (num * 2);
        }
        else
        {
            counter = 1
            sum2 += num;
        }
    }

    all = sum2 + sum1;

    if (all % 10 == 0)
    {
        return true;
    }
    return false;


}
