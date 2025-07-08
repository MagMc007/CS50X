#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <cs50.h>

int main(int argc, char *argv[])
{
    //commad line vrification
    if (argc != 2)
    {
        printf("Usage: ./recover FILE\n");
        return 1;
    }

    //open memory
    FILE *card = fopen(argv[1], "r");
    if (card == NULL)
    {
        return 1;
    }

    //buffer created
    uint8_t buffer[512];


    int filecount = 0;
    char filename[8];
    bool fileopened = false;
    FILE *openedfile = NULL;

    //read until card end
    while(fread(buffer, 1, 512, card) == 512)
    {//read 512 junk of bytes into a buffer

        //if it is a start of a jpeg
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff && (buffer[3] & 0xf0) == 0xe0)
        {
            //close if there are any opened files
            if (fileopened)
            {
                fclose(openedfile);
            }
            else
            {
                fileopened = true;
            }

            //prepare filename and open it
            sprintf(filename, "%03i.jpg", filecount++);
            openedfile = fopen(filename, "w");

            if (openedfile == NULL)
            {
                fclose(card);
                return 1;
            }
            //write to file
            fwrite(buffer, 1, 512, openedfile);

        }
        else if (fileopened)
        {
            //keep wrting to the opened file
            fwrite(buffer, 1, 512, openedfile);
        }


        //if not start of jpeg
            //keep writitng to buffer
    }
    //close all files
    if (openedfile != NULL) fclose(openedfile);
    fclose(card);
    return 0;
}
