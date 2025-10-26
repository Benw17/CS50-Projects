// Implements a dictionary's functionality
#include "dictionary.h"
#include <cs50.h>
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

// : Choose number of buckets in hash table
const unsigned int N = 17576;

// Length of the alphabet
const int ALPHABET = 26;
int array[ALPHABET][ALPHABET][ALPHABET];

// Hash table
node *table[N];

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    int hashed_value = hash(word);

    // Loop through searching using strcmp

    if (table[hashed_value] == NULL)
    {
        return false;
    }

    node *tmp = table[hashed_value];

    while ((tmp != NULL))
    {
        if (strcasecmp(tmp->word, word) == 0)
        {
            return true;
        }
        tmp = tmp->next;
    }

    return false;
}
// Hashes word to a number
unsigned int hash(const char *word)
{
    int first_letter = (toupper(word[0]) - 'A');
    int second_letter = 0;
    int third_letter = 0;

    if (word[1] == '\0') // I still think there's a bug in here where as if the third letter is a
                         // null is might return an invalid value.
    {
        return array[first_letter][second_letter][third_letter];
    }

    if (word[1] != '\'')
    {
        if (isalpha(word[1]) != 0)
        {
            second_letter = (toupper(word[1]) - 'A');
        }
    }
    if (word[2] != '\'')
    {
        if (isalpha(word[2]) != 0)
        {
            third_letter = (toupper(word[2]) - 'A');
        }
    }
    return array[first_letter][second_letter][third_letter];
}
// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    // Open the dictionary file
    FILE *source = fopen(dictionary, "r");
    if (source == NULL)
    {
        return false;
    }
    for (int a = 0; a < ALPHABET; a++)
    {
        for (int b = 0; b < ALPHABET; b++)
        {
            for (int c = 0; c < ALPHABET; c++)
            {
                array[a][b][c] = (a * (ALPHABET * ALPHABET)) + (b * ALPHABET) + c;
            }
        }
    }
    char buffer[LENGTH]; // Read each word in the file
    int hash_value;      // Add each word to the hash table
    bool dictionary_loaded = false;

    memset(buffer, 0, sizeof(buffer));

    while (fscanf(source, "%s", buffer) != EOF)
    {
        // Check if the table has any existing entries in the hash array
        hash_value = hash(buffer);

        if ((table[hash_value] == NULL) && (hash_value >= 0) && (hash_value < N))
        {
            node *first_node = malloc(sizeof(node));
            if (first_node == NULL)
            {
                fclose(source);
                return false;
            }
            for (int i = 0; i < LENGTH; i++)
            {
                if ((isalpha(buffer[i]) != 0) || ((buffer[i]) == '\''))
                {
                    first_node->word[i] = buffer[i];
                }
                if ((isalpha(buffer[i]) == 0) && (buffer[i] != '\''))
                {
                    first_node->word[i] = '\0';
                }
            }
            table[hash_value] = first_node;
            first_node->next = NULL;
            memset(buffer, 0, sizeof(buffer));
        }
        // Now we have to scan the [hash_value] to find where a new node needs to be created

        else if (table[hash_value] != NULL && (hash_value >= 0) && (hash_value < N))
        {
            node *ptr = table[hash_value];

            while (ptr != NULL)
            {
                if (strcmp(ptr->word, buffer) == 0)
                {
                    break;
                }
                if (ptr->next == NULL)
                {
                    break;
                }
                ptr = ptr->next; // Trying to find the node with the NULL next pointer
            }

            node *new_node = malloc(sizeof(node)); // Allocate new space for a node
            if (new_node == NULL)
            {
                fclose(source);
                return false;
            }

            for (int i = 0; i < LENGTH;
                 i++) // Print the dictionary word stored in buffer into the new node's word portion
            {
                if ((isalpha(buffer[i]) != 0) ||
                    ((buffer[i]) ==
                     '\'')) // This prints only the character if it's alphabetical or a '
                {
                    new_node->word[i] = buffer[i];
                }
                else if ((isalpha(buffer[i]) == 0) &&
                         ((buffer[i]) !=
                          '\'')) // When it detects a non alphabetical character it will then assume
                                 // the string is complete and write the rest of it as 0's
                {
                    new_node->word[i] = '\0';
                }
            }
            new_node->next = NULL;
            ptr->next = new_node;
            memset(buffer, 0, sizeof(buffer));
        }
    }
    dictionary_loaded = true;
    fclose(source); // Close the disctionary file
    return dictionary_loaded;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    int size_of = 0;

    for (int i = 0; i < N; i++) // This will traverse the table array checking for NULL pointers, if
                                // all are null it will return 0.
    {
        if (table[i] != NULL) // If the table array has pointers to nodes it will then begin
                              // searching each hash table pointer
        {
            node *tmp = table[i];
            while (tmp != NULL)
            {
                tmp = tmp->next;
                size_of++;
            }
        }
    }
    return size_of;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    for (int i = 0; i < N; i++)
    {
        node *unload_ptr = table[i];

        while (unload_ptr != NULL)
        {
            node *temp = unload_ptr;
            unload_ptr = unload_ptr->next;
            free(temp);
        }
        table[i] = NULL;
    }
    return true;
}
