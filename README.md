## Compilador C → Python

Un compilador que **traduce código fuente en C a código Python** mediante un proceso estructurado de análisis léxico, sintáctico y 
generación de código, por lo tanto, este proyecto implementa un compilador fuente-a-fuente cuyo objetivo es transformar programas escritos en 
C (sintaxis básica) en su equivalente funcional en Python.

El proyecto incluye dos enfoques:

1. Implementación manual en Python de las fases clásicas del compilador
   (léxico, sintáctico y semántico).
2. Implementación formal utilizando Flex y Bison para la generación
   automática del traductor C → Python.
---

##  Descripción

El compilador realiza las siguientes etapas:
- Lectura del archivo fuente en C.
- Análisis Léxico (Tokenización mediante AFD).
- Análisis Sintáctico (Parser LR (Bottom-Up)).
- Generación de Código Python.
- Escritura del archivo resultante.

Actualmente soporta:
- Declaración de variables
- Funciones básicas
- Operadores aritméticos
- Estructuras de control (`if`, `while`)
- Conversión de `printf` a `print`

---

#  Fases del Compilador
Un compilador tradicional se divide en fases bien definidas y este proyecto implementa explícitamente cada una de ellas, de la siguiente manera:

## Analizador Léxico

### Algoritmo: Autómata Finito Determinista (AFD)

La tokenización se realiza mediante un **AFD implícito**, que permite reconocer patrones del lenguaje C.

### Funcionamiento

1. Se lee el archivo como una cadena de texto.
2. Se recorre carácter por carácter (barrido lineal).
3. Según el carácter actual:
   - Se cambia de estado en el autómata.
   - Se construye el lexema.
4. Al alcanzar un estado de aceptación:
   - Se genera un token.
   - Se almacena en una lista estructurada.

### Tokens reconocidos

- Palabras reservadas (`int`, `if`, `while`, etc.)
- Identificadores
- Constantes numéricas
- Operadores (`+`, `-`, `*`, `/`)
- Símbolos especiales (`{}`, `()`, `;`)

---

## Analizador Sintáctico

### Algoritmo: Parser LR (Bottom-Up)

El análisis sintáctico se implementa mediante un Parser LR (Bottom-Up), construido formalmente a partir del cálculo de:

- Conjuntos FIRST
- Conjuntos FOLLOW
- Colección Canónica de Ítems LR
- Construcción de la Tabla LR

Este enfoque pertenece a la familia de analizadores bottom-up, donde el parser construye la derivación del programa mediante operaciones de shift y reduce, utilizando una pila de estados y una tabla de decisiones.

Funcionamiento:
- Recibe la lista de tokens generada por el analizador léxico.
- Inicializa una pila de estados.
- Consulta la tabla ACTION/GOTO para determinar la operación a ejecutar.
- Realiza operaciones:
   - Shift (Desplazamiento): inserta el token en la pila.
   - Reduce (Reducción): aplica una producción de la gramática.
   - Accept: acepta la cadena.
   - Error: reporta error sintáctico.

---
## Analizador Semántico

El análisis semántico valida la coherencia lógica del programa después de que la sintaxis ha sido verificada ya que un programa puede ser 
sintácticamente correcto pero semánticamente inválido. Esta fase garantiza consistencia antes de generar código Python.

Responsabilidades
- Verificar que las variables estén declaradas antes de usarse.
- Evitar redeclaraciones en el mismo ámbito.
- Validar tipos básicos en expresiones.
- Verificar llamadas a funciones.
- Controlar coherencia en estructuras de control.


---

## Generador de Código

### Transformaciones principales

| C | Python |
|----|--------|
| `printf()` | `print()` |
| `int main()` | `def main():` |
| `{}` | Indentación |
| `;` | Eliminado |

La generación de código se implementa mediante acciones semánticas definidas en el archivo .y de Bison.
Cada reducción en la gramática activa reglas que producen el código Python equivalente.

El flujo general es:
- Flex (.l) realiza el análisis léxico.
- Bison (.y) construye el parser LR.
- Durante las reducciones, se ejecutan acciones semánticas que generan el código Python.
- Se escribe el archivo de salida.

Este enfoque corresponde a una traducción dirigida por sintaxis (Syntax-Directed Translation) implementada directamente en el parser LR generado por Bison.


---

## Flujo General del compilador

```text
Archivo C
   ↓
Análisis Léxico
   ↓
Análisis Sintáctico
   ↓
Análisis Semántico
   ↓
Generación de Código Python
   ↓
Archivo Python
```

---

## Requisitos
- Para la versión con Flex y Bison
Instalar MSYS2 desde:
```text
https://www.msys2.org/
```

- Abrir la terminal MSYS2 MinGW64 y ejecutar:
```text
pacman -S mingw-w64-x86_64-flex mingw-w64-x86_64-bison mingw-w64-x86_64-gcc
```

- Para la interfaz gráfica en Python
Instalar la dependencia necesaria:
```text
python -m pip install pillow
 ```
---
# Arquitectura del Proyecto
```text
Compilador-C-a-Python/
├── Capa_de_presentacion/    # Interfaz / entrada y salida 
├── Capa_de_persistencia/    # Módulos de lectura/escritura de archivos
├── Archivo_Pruebas/         # Ejemplos de código para probar
└── main.py                  # Script principal para ejecutar el compilador
```

