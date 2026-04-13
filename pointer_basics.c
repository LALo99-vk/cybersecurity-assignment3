#include <stdio.h>

int main() {
    int port = 80;
    int *ptr = &port;

    printf("Using variable: %d\n", port);
    printf("Using pointer: %d\n", *ptr);

   *ptr = 443;

    printf("Updated value: %d\n", port);

    return 0;
}

