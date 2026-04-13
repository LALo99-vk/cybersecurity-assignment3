#include <stdio.h>
#include <string.h>

int main() {
    char buffer[16];

    printf("Enter input: ");
    fgets(buffer,100,stdin);

    printf("You entered: %s\n", buffer);

    return 0;
}
