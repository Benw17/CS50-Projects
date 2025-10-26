#include <cs50.h>
#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#include <strings.h>

int printer(string plain, string KEY);

int main(int argc, char **substitution)
{

    if (argc != 2) // Firstly we have to make sure the key is eligble or cancel the program, this checks for the # of arguements
    {
        printf("You don't have the right number of arguements.\n");

        return 1;
    }

    int length = strlen(substitution[1]);
    string strings = substitution[1]; // Have to change the command line argument into a string

    if (length != 26)
    {
        printf("Key must contain 26 Characters.\n"); // Checking the length of the key to check eligibility

        return 1;
    }

    for (int i = 0; i < length; i++) // This is just a loop to ensure that all 26 characters are Alphabetical.
    {
        if ((isalpha(strings[i])) == 0)
        {
            printf("Key must contain 26 Characters.\n");

            return 1;
        }
    }

    for (int i = 0; i < length; i++) // Using a loop inside a loop to check for repeat characters.
    {
        for (int j = 0; j < length; j++)
        {
            if (tolower(strings[i]) == tolower(strings[j]))
            {
                if (i != j) // Without this line the program will always fail as it detects the same character as a repeat.
                {
                    printf("You cannot repeat characters.\n");
                    return 1;
                }
            }
        }
    }
    string plaincode = get_string("Plaintext: ");

    printer(plaincode, substitution[1]);

    return 0;
}

int printer(string plain, string KEY)
{
    char Alphabet[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    int length = strlen(plain);
    int alength = strlen(Alphabet);

    printf("ciphertext: ");

    for (int i = 0; i <= length; i++)
    {
        for (int j = 0; j <= alength; j++)
        {
            if (islower(plain[i]) != 0)
            {
                if (plain[i] == tolower(Alphabet[j]))
                {
                    printf("%c", tolower(KEY[j]));
                }
            }

            if (isupper(plain[i]) != 0)
            {
                if (plain[i] == toupper(Alphabet[j]))
                {
                    printf("%c", toupper(KEY[j]));
                }
            }
        }
        if (ispunct(plain[i]) != 0)
        {
            printf("%c", plain[i]);
        }
        if (isdigit(plain[i]) != 0)
        {
            printf("%c", plain[i]);
        }
        if (isspace(plain[i]) != 0)
        {
            printf("%c", plain[i]);
        }
    }

    printf("\n");

    return 0;
}
