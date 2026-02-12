#include <stdio.h>

// Declaración de funciones
float sumar(float a, float b);
float restar(float a, float b);
float multiplicar(float a, float b);
float dividir(float a, float b);

int main() {
    int opcion;
    float num1, num2, resultado;

    printf("=== Calculadora con funciones ===\n");
    printf("1. Suma\n");
    printf("2. Resta\n");
    printf("3. Multiplicacion\n");
    printf("4. Division\n");
    printf("Elige una opcion: ");
    scanf("%d", &opcion);

    printf("Ingresa el primer numero: ");
    scanf("%f", &num1);

    printf("Ingresa el segundo numero: ");
    scanf("%f", &num2);

    switch(opcion) {
        case 1:
            resultado = sumar(num1, num2);
            printf("Resultado: %.2f\n", resultado);
            break;

        case 2:
            resultado = restar(num1, num2);
            printf("Resultado: %.2f\n", resultado);
            break;

        case 3:
            resultado = multiplicar(num1, num2);
            printf("Resultado: %.2f\n", resultado);
            break;

        case 4:
            resultado = dividir(num1, num2);
            printf("Resultado: %.2f\n", resultado);
            break;

        default:
            printf("Opcion invalida.\n");
            break;
    }

    return 0;
}

// Definiciones de funciones
float sumar(float a, float b) {
    return a + b;
}

float restar(float a, float b) {
    return a - b;
}

float multiplicar(float a, float b) {
    return a * b;
}

float dividir(float a, float b) {
    if (b != 0)
        return a / b;
    else {
        printf("Error: division entre cero.\n");
        return 0;
    }
}
