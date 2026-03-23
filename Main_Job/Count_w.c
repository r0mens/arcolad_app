#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <windows.h>

#define BUFF_SIZE 256

HANDLE hSerial;
char buffer[BUFF_SIZE];

void read_serial_data() {
    DWORD bytesRead;
    if (ReadFile(hSerial, buffer, BUFF_SIZE, &bytesRead, NULL)) {
        buffer[bytesRead] = '\0';
        printf("%s", buffer);
    }
    else {
        printf("Error reading from serial port.\n");
    }
}

int main() {
    hSerial = CreateFile("COM4", GENERIC_READ | GENERIC_WRITE, 0, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
    if (hSerial == INVALID_HANDLE_VALUE) {
        fprintf(stderr, "Error opening serial port.\n");
        return 1;
    }

    DCB dcbSerialParams = { 0 };
    dcbSerialParams.DCBlength = sizeof(dcbSerialParams);
    if (!GetCommState(hSerial, &dcbSerialParams)) {
        fprintf(stderr, "Error getting serial port state.\n");
        CloseHandle(hSerial);
        return 1;
    }
    dcbSerialParams.BaudRate = CBR_4800;
    dcbSerialParams.ByteSize = 8;
    dcbSerialParams.StopBits = ONESTOPBIT;
    dcbSerialParams.Parity = NOPARITY;
    if (!SetCommState(hSerial, &dcbSerialParams)) {
        fprintf(stderr, "Error setting serial port state.\n");
        CloseHandle(hSerial);
        return 1;
    }

    printf("Waiting for data from the scales...\n");

    while (1) {
        read_serial_data();
        Sleep(100);
    }

    CloseHandle(hSerial);
    return 0;
}
