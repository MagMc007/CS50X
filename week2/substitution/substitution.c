#include <stdio.h>
#include <cs50.h>
#include <ctype.h>
#include <string.h>


bool only_letters(string s);
bool check_repetition(string s);
char encipher(char c, string s);


int main(int argc, string argv[])
{

    //handle command line args and prompt for input
    if (argc != 2)
    {
        printf("Usage: ./substitution KEY\n");
        return 1;

    }
    else if (strlen(argv[1]) != 26)
    {
        printf("Key must contain 26 characters.\n");
        return 1;
    }
    else if (!(only_letters(argv[1])))
    {
        printf("Key must only contain alphabetic characters.\n");
        return 1;
    }
    else if (!(check_repetition(argv[1])))
    {
        printf("Key mus not contain repeated characters.\n");
        return 1;
    }
    else
    {
        string plain = get_string("plaintext:  ");
        printf("ciphertext: ");
        for (int i = 0, len = strlen(plain); i < len; i++)
        {
            if (isalpha(plain[i]))
            {
                if isupper(plain[i]){
                    char letter = encipher(plain[i], argv[1]);
                    printf("%c", toupper(letter));
                }
                else
                {
                    char letter = encipher(plain[i], argv[1]);
                    printf("%c", tolower(letter));
                }
            }
            else
            {
                printf("%c", plain[i]);
            }
        }
        printf("\n");
    }
}

bool only_letters(string s)
{
    for (int i = 0, len = strlen(s); i < len; i++)
    {
        if (!(isalpha(s[i])))
        {
            return false;
        }
    }
    return true;
}

bool check_repetition(string s)
{

    int counter = 0;
    for (int i = 0; i < 26; i++)
    {
        counter += (int) toupper(s[i]);
    }
    if (counter == 2015)
    {
        return true;
    }
    return false;

}

char encipher(char c, string s)
{
    if (isupper(c))
    {
        int index = (int) c - 65;
        return s[index];
    }
    else if (islower(c))
    {
        int index = (int) c - 97;
        return s[index];
    }
    else
    {
        return c;
    }
}
