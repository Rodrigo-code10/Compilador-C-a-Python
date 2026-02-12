#include <stdio.h>

int main() {
    int opcion
    float num1 num2 resultado;

    printf("=== Calculadora con switch-case ===\n");
    printf("1. Suma\n");
    printf("2. Resta\n");
    printf("3. Multiplicacion\n");
    printf("4. Division\n");
    printf("Elige una opcion: ")
    scanf("%d", opcion);   // Falta &

    printf("Ingresa el primer numero: ");
    scanf("%f", num1);     //  Falta &

    printf("Ingresa el segundo numero: ");
    scanf("%f" &num2)      // Falta coma, mal colocados los argumentos

    switch(opcion) {
        case 1:
            resultado = num1 + num2
            printf("Resultado: %f\n", resultado) //  Falta ; en ambas líneas
            break

        case 2:
            resultado = num1 - num2;
            printf("Resultado: %f\n", resultado);
            //  Falta break

        case 3:
            resultado = num1 * num2;
            printf("Resultado: %f\n", resultado);
            break;

        case 4:
            if (num2 = 0) {   //  Error: debería ser == para comparar
                printf("Division por cero!\n");
            } else {
                resultado = num1 / num2;
                printf("Resultado: %f\n", resultado);
            }
            break;

        default:
            printf("Opcion invalida.\n")
            break;
    }

    return 0
}