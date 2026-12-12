#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <stdio.h>

int* twoSum(int*, int, int, int*);
bool isValid(char*);
int maxProfit(int*, int);

int main(void) {
    int count = 0;
    int numbers[] = {2, 7, 11, 15};
    int* pair = twoSum(numbers, 4, 9, &count);
    assert(pair && count == 2 && pair[0] == 0 && pair[1] == 1);
    free(pair);
    int repeated[] = {3, 3};
    pair = twoSum(repeated, 2, 6, &count);
    assert(pair && count == 2 && pair[0] == 0 && pair[1] == 1);
    free(pair);
    int missing[] = {1, 2};
    pair = twoSum(missing, 2, 10, &count);
    assert(pair == NULL && count == 0);

    assert(isValid("()[]{}"));
    assert(isValid("{[()]}") );
    assert(isValid(""));
    assert(!isValid("([)]"));
    assert(!isValid("(("));
    assert(!isValid("]"));

    int prices1[] = {7, 1, 5, 3, 6, 4};
    int prices2[] = {7, 6, 4, 3, 1};
    int prices3[] = {5};
    assert(maxProfit(prices1, 6) == 5);
    assert(maxProfit(prices2, 5) == 0);
    assert(maxProfit(prices3, 1) == 0);
    puts("12 local assertions passed");
    return 0;
}
