#include "helpers.h"
#include <math.h>

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            float average = 0.0;

            average += image[i][j].rgbtRed;
            average += image[i][j].rgbtGreen;
            average += image[i][j].rgbtBlue;

            average = round(average / 3);

            image[i][j].rgbtRed = average;
            image[i][j].rgbtGreen = average;
            image[i][j].rgbtBlue = average;
        }
    }
    return;
}
// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE sepia[height][width];

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            sepia[i][j] = image[i][j];
        }
    }

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int originalRed = image[i][j].rgbtRed;
            int originalGreen = image[i][j].rgbtGreen;
            int originalBlue = image[i][j].rgbtBlue;

            int newRed = round(0.393 * originalRed + 0.769 * originalGreen + 0.189 * originalBlue);
            int newGreen =
                round(0.349 * originalRed + 0.686 * originalGreen + 0.168 * originalBlue);
            int newBlue = round(0.272 * originalRed + 0.534 * originalGreen + 0.131 * originalBlue);

            if (newRed > 255)
            {
                newRed = 255;
            }
            if (newGreen > 255)
            {
                newGreen = 255;
            }

            if (newBlue > 255)
            {
                newBlue = 255;
            }

            sepia[i][j].rgbtRed = newRed;
            sepia[i][j].rgbtGreen = newGreen;
            sepia[i][j].rgbtBlue = newBlue;
        }
    }

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            image[i][j] = sepia[i][j];
        }
    }

    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    for (int i = 0; i < height; i++)
    {
        int half = round((float) 1 / 2 * width);

        for (int j = 0; j < width; j++)
        {
            while (j < half)
            {
                RGBTRIPLE temp = image[i][j];
                image[i][j] = image[i][width - 1 - j];
                image[i][width - 1 - j] = temp;
                break;
            }
        }
    }

    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE blurred[height][width];

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            int counter = 0;

            float sumRed = 0.0;
            float sumGreen = 0.0;
            float sumBlue = 0.0;

            for (int x = -1; x <= 1; x++)
            {
                int y = i + x;

                if (y >= 0 && y < height)
                {
                    for (int a = -1; a <= 1; a++)
                    {
                        int b = j + a;

                        if (b >= 0 && b < width)
                        {
                            sumRed += round((image[y][b]).rgbtRed);
                            sumGreen += round((image[y][b]).rgbtGreen);
                            sumBlue += round((image[y][b]).rgbtBlue);
                            counter++;
                        }
                    }
                }
            }
            blurred[i][j].rgbtRed = round(sumRed / counter);
            blurred[i][j].rgbtGreen = round(sumGreen / counter);
            blurred[i][j].rgbtBlue = round(sumBlue / counter);
        }
    }
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            image[i][j] = blurred[i][j];
        }
    }

    return;
}
