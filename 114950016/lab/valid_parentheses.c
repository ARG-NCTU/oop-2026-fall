#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

/* LeetCode 20: LIFO matching of bracket types. */
bool isValid(char* s) {
    size_t n = strlen(s);
    if (n % 2 != 0) return false;
    char* opened = malloc(n ? n : 1);
    if (!opened) return false;
    size_t size = 0;
    for (size_t k = 0; k < n; ++k) {
        char c = s[k];
        if (c == '(' || c == '[' || c == '{') {
            opened[size++] = c;
        } else {
            if (size == 0) { free(opened); return false; }
            char top = opened[--size];
            if (!((top == '(' && c == ')') ||
                  (top == '[' && c == ']') ||
                  (top == '{' && c == '}'))) {
                free(opened);
                return false;
            }
        }
    }
    bool matched = (size == 0);
    free(opened);
    return matched;
}
