#include <stdio.h>
#include <arpa/inet.h>
#include <unistd.h>

int scan_port(int port) {
    int sock;
    struct sockaddr_in server;

    sock = socket(AF_INET, SOCK_STREAM, 0);

    server.sin_addr.s_addr = inet_addr("127.0.0.1");
    server.sin_family = AF_INET;
    server.sin_port = htons(port);

    int result = connect(sock, (struct sockaddr *)&server, sizeof(server));

    close(sock);
    return result;
}

int main() {
    int ports[] = {22, 80, 443, 3306};

    for (int i = 0; i < 4; i++) {
        if (scan_port(ports[i]) == 0)
            printf("Port %d: OPEN\n", ports[i]);
        else
            printf("Port %d: CLOSED\n", ports[i]);
    }

    return 0;
}
