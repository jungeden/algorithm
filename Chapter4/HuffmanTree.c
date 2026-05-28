#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    FILE *fp = fopen("example.txt", "r");
    int ch;
    struct Pair
    {
        char ch;
        int count;
    };
    struct Pair arr[26];
    if (fp == NULL)
    {
        printf("파일 열기 실패\n");
        return 1;
    }

    int count[256] = {0};

    while ((ch = fgetc(fp)) != EOF)
    {
        if ('a' <= ch && ch <= 'z')
            count[ch]++;
    }

    for (int i = 0; i < 26; i++)
    {
        arr[i].ch = 'a' + i;
        arr[i].count = count['a' + i];
    }
    for (int i = 0; i < 25; i++)
    {
        for (int j = 0; j < 25 - i; j++)
        {
            if (arr[j].count > arr[j + 1].count)
            {
                struct Pair temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }

    fclose(fp);
    return 0;
}
