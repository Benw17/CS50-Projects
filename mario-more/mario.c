#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int height;
    do
    {
        height = get_int("Height: ");
    }
    while (height < 1 || height > 8);

    for (int i = 1; i <= height; i++)
    {

        for (int x = 0; x < (height - i); x++)
        {
            printf(" ");
        }
        for (int y = 0; y < i; y++)
        {
            printf("#");
        }
        for (int z = 0; z < 2; z++)
        {
            printf(" ");
        }
        for (int p = 0; p < i; p++)
        {
            printf("#");
        }

        printf("\n");
    }
}
