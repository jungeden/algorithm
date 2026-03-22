// 1.1 최대 숫자 찾기
// 순차 탐색 (Sequential Search)

#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main()
{
    int randomnum[10] = {};
    int max = 0;
    srand((unsigned int)time(NULL));
    for (int i = 0; i < 10; i++)
    {

        int num = rand() % 100 + 1;
        randomnum[i] = num;
        if (max < randomnum[i])
        {
            max = randomnum[i];
        }
    }
    printf("random [");
    for (int i = 0; i < 10; i++)
    {
        printf("%d", randomnum[i]);

        if (i < 9)
            printf(" ");
    }
    printf("]");
    printf("최대 숫자: %d\n", max);
    return 0;
}