#include <stdio.h>
#include <cs50.h>
#include <ctype.h>
#include <string.h>
#include <stdlib.h>

char rotate(char c, int key);
bool only_digits(string s);


int main(int argc, string argv[])
{

    //handle command line args and prompt for input
    if (argc != 2 || !(only_digits(argv[1])))
    {
        printf("Usage: ./caeasar key\n");
        return 1;
    }
    else
    {   //get the plain text
        string plain = get_string("plaintext:  ");
        printf("ciphertext: ");

        for (int i = 0, len = strlen(plain); i < len; i++)
        {
            if (isalpha(plain[i]))
            {
                printf("%c", rotate((char) plain[i], atoi(argv[1])));
            }
            else
            {
                printf("%c", plain[i]);
            }
        }
        printf("\n");

    }

}

//verify if argv[1] is a number
bool only_digits(string s)
{
    for (int i = 0, len = strlen(s); i < len; i++)
    {
        if (!(isdigit(s[i])))
        {
            return false;
        }
    }
    return true;
}


char rotate(char c, int key)
{
    if (isupper(c))
    {
        int ciphered_int = (int) c - 65;
        char ciphered_char = (char) (((ciphered_int + key)%26) + 65);
        return ciphered_char;
    }
    else if (islower(c))
    {
        int ciphered_int = (int) c - 97;
        char ciphered_char = (char) (((ciphered_int + key)%26) + 97);
        return ciphered_char;
    }
    else
    {
        return c;
    }
}
