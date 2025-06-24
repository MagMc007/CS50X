#include <cs50.h>
#include <stdio.h>

void print_row(int space, int leftbrick, int rightbrick);
int main(void)
{
    int height;
    do
    {
        height = get_int("Height: ");
    } while(height < 1 || height > 8);

    for (int i = 0; i < height; i++)
    {
        print_row(height - (i + 1), i + 1, i + 1);
    }
}

void print_row(int space, int leftbrick, int rightbrick)
{

    for (int s = 0; s < space; s++)
    {
        printf(" ");
    }

    for (int lb = 0; lb < leftbrick; lb++)
    {
        printf("#");
    }

    printf("  ");

    for (int rb = 0; rb < rightbrick; rb++)
    {
        printf("#");
    }
    printf("\n");
}
