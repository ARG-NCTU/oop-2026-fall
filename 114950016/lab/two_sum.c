#include <stdlib.h>

/* LeetCode 1: caller owns and frees the returned two-element array. */
int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    *returnSize = 0;
    for (int left = 0; left < numsSize - 1; ++left) {
        for (int right = left + 1; right < numsSize; ++right) {
            if ((long long)nums[left] + nums[right] == target) {
                int* indices = malloc(2 * sizeof(*indices));
                if (!indices) return NULL;
                indices[0] = left;
                indices[1] = right;
                *returnSize = 2;
                return indices;
            }
        }
    }
    return NULL;
}
