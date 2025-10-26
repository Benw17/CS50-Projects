#include <cs50.h>
#include <stdio.h>

int main(void)
{
    long credit = get_long("Number: ");
    int sum = 0; int num = 0; int remainder = 0; int sum2 = 0;
    long keepcredits = credit;
    long keepcredits2 = credit;
    int counter = 2;
    int counter2 = 1;
    bool valid = false;

    while (keepcredits2 > 9)
    {
        keepcredits2 = keepcredits2 / 10, counter2++;
    }

    if ((counter2 != 14) && ((counter2 <= 12) || (counter2 >= 17)))
    {
        printf("INVALID\n");
        return 0;
    }
    while (keepcredits > 0)
    {
        num = ((keepcredits / 10) % 10) * 2;
        while (num > 0)
        {
            remainder = num % 10;
            sum = sum + remainder;
            num = num / 10;
        }
        keepcredits = keepcredits / 100;
    }

    remainder = 0;
    keepcredits = credit;

    while (keepcredits > 0)
    {
        remainder = keepcredits % 10;
        sum2 += remainder;
        keepcredits /= 100;
    }
    if (((sum + sum2) % 10) == 0)
    {
        valid = true;
    }
    if (((sum + sum2) % 10) != 0)
    {
        printf("INVALID\n");
        return 0;
    }

    while (credit > 99)
    {

        credit = credit / 10, counter++;
    }

    if (((credit == 34) || (credit == 37)) &&
        (counter == 15)) /*If starts with 34 || 37 && has 15 digits continue to check sum*/
    {
        printf("AMEX\n");
    }
    else if (((credit >= 51) && (credit <= 55)) &&
             (counter == 16)) /*If starts with 51-55 || has 16 digits continue to check sum*/
    {
        printf("MASTERCARD\n");
    }
    else if (((credit >= 40) && (credit <= 49)) &&
             ((counter == 13) || (counter == 16))) /*If starts with 4 && has 13 || 16 digits*/
    {
        printf("VISA\n");
    }
    else
    {
        printf("INVALID\n");
    }

    return 0;
}
