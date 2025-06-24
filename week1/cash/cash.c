#include <cs50.h>
#include <stdio.h>

int calculate_quarters(int cents);
int calculate_dimes(int cents);
int calculate_nickels(int cents);
int calculate_pennies(int cents);
int main(void)
{
    int cents, quarter, penny, dime, nickel, total;
    do
    {
        cents = get_int("Change owned: ");
    }
    while (cents < 0);

    quarter = calculate_quarters(cents);
    cents -= (quarter * 25);

    dime = calculate_dimes(cents);
    cents -= (dime * 10);

    nickel = calculate_nickels(cents);
    cents -= (nickel * 5);

    penny = calculate_pennies(cents);

    total = quarter + dime + nickel + penny;
    printf("%i\n", total);
}

int calculate_quarters(int cents)
{
    // Calculate how many quarters you should give customer
    int quarters = 0;
    while (cents >= 25)
    {
        quarters++;
        cents = cents - 25;
    }
    return quarters;
}
int calculate_dimes(int cents)
{
    // Calculate how many quarters you should give customer
    int dimes = 0;
    while (cents >= 10)
    {
        dimes++;
        cents = cents - 10;
    }
    return dimes;
}
int calculate_nickels(int cents)
{
    // Calculate how many quarters you should give customer
    int nickels = 0;
    while (cents >= 5)
    {
        nickels++;
        cents = cents - 5;
    }
    return nickels;
}
int calculate_pennies(int cents)
{
    // Calculate how many quarters you should give customer
    int pennies = cents;
    return pennies;
}
