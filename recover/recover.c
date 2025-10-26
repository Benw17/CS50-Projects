#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CAMERA_STORAGE_SIZE 512

typedef uint8_t BYTE;

int main(int argc, char *argv[])
{
    if (argc != 2)
    {
        printf("Incorrect number of inputs\n");
        return 1;
    }

    FILE *file = fopen(argv[1], "r");

    if (file == NULL)
    {
        printf("File could not be opened\n");
        return 1;
    }

    BYTE buffer[CAMERA_STORAGE_SIZE];
    int counter = 0;
    FILE *output_file = NULL;
    char filename[8];

    while (fread(buffer, sizeof(BYTE), CAMERA_STORAGE_SIZE, file) != 0)
    {
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff &&
            (buffer[3] & 0xf0) == 0xe0)
        {
            if (output_file != NULL)
            {
                fclose(output_file);
            }

            sprintf(filename, "%03i.jpg", counter);
            output_file = fopen(filename, "w");

            if (output_file == NULL)
            {
                printf("Error opening file %i\n", counter);
                fclose(file);
                return 1;
            }

            counter++;
        }

        if (output_file != NULL)
        {
            fwrite(buffer, sizeof(BYTE), CAMERA_STORAGE_SIZE, output_file);
        }
    }

    if (output_file != NULL)
    {
        fclose(output_file);
    }

    fclose(file);
    return 0;
}
