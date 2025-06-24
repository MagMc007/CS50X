#include <stdio.h>
#include <cs50.h>
#include <string.h>
#include <ctype.h>
#include <math.h>

int get_num_letters(string s);
int get_num_words(string s);
int get_num_sentences(string s);
float get_index(float lett, float word, float sent);


int main(void)
{
    string text = get_string("Text: ");
    //get the number of letters

    float letters = get_num_letters(text);

    //get the number of words
    float words = get_num_words(text);


    //get the number of sentences
    float sentences = get_num_sentences(text);

    //get index
    float index = get_index(letters, words, sentences);

 
    //coditions for score and last output
    if (index >= 16)
    {
        printf("Grade 16+\n");
    }
    else if (index < 1)
    {
        printf("Before Grade 1\n");
    }
    else
    {
        int score = round(index);
        printf("Grade %i\n", score);
    }

}

int get_num_letters(string s)
{

    int letters = 0;

    for (int i = 0, len = strlen(s); i < len; i++)
    {
        if (isalnum(s[i]))
        {
            letters++;
        }
    }

    return letters;
}

int get_num_words(string s)
{
    int words = 0;

    for (int i = 0, len = strlen(s); i < len; i++)
    {
        if (isspace(s[i]))
        {
            words++;
        }
    }
    return words + 1;
}

int get_num_sentences(string s)
{
    int sentences = 0;

    for (int i = 0, len = strlen(s); i < len; i++)
    {
        if (s[i] == '?' || s[i] == '!' || s[i] == '.')
        {
            sentences++;
        }
    }
    return sentences;
}

float get_index(float lett, float word, float sent)
{

    float avglett = (lett / word) * 100.0;
    float avgsent = (sent / word) * 100.0;
    float index = 0.0588 * avglett - 0.296 * avgsent - 15.8;

    return index;
}

