#include <cs50.h>
#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

double sentences = 0;
double words1 = 1;
double words2 = 1;
double punct = 0;
double letters = 0;
double SentencesCounter = 0;

double Num_Words(string letter);
double Sentences(string Sentences);

int main(void)
{
    string Text = get_string("Input the text and I'll tell you the reading level: ");

    Num_Words(Text);
    Sentences(Text);
    double reading_level = (0.0588 * letters - 0.296 * SentencesCounter - 15.8);

    if (reading_level < 1)
    {
        printf("Before Grade 1\n");
    }

    if (reading_level > 16)
    {
        printf("Grade 16+\n");
    }
    else if ((reading_level > 1) && (reading_level <= 16))
    {
        printf("Grade %d\n", (int) round(reading_level));
    }
}

double Sentences(string NumSentences)
{
    double length = strlen(NumSentences);

    for (int i = 0; i < length; i++) 
    {
        if (isspace(NumSentences[i]))
        {
            words1++;
        }
    }

    for (int i = 0; i < length; i++)
    {
        if ((NumSentences[i]) == '.' || (NumSentences[i]) == '?' || (NumSentences[i] == '!'))
        {
            SentencesCounter++;
        }
    }

    SentencesCounter = ((SentencesCounter / words1) * 100);

    return SentencesCounter;
}

double Num_Words(string NumLetters)
{
    double length = strlen(NumLetters);

    for (int i = 0; i < length; i++)
    {
        if (isspace(NumLetters[i]))
        {
            words2++;
        }
    }
    for (int i = 0; i < length; i++)
    {
        if (ispunct(NumLetters[i]))
        {
            punct++;
        }
    }

    double counting = length - words2 - (punct - 1);

    if (words2 != 100)
    {

        letters = (counting / words2) * 100;
    }
    return letters;
}
