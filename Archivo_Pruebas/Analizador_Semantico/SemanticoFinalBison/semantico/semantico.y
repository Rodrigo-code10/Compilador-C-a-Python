/*
 * semantico.y - Analizador Sintáctico y traductor C-like a Python
 */

%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>

extern int yylineno;
extern FILE *yyin;

FILE *ftokens;
FILE *ftrad;
FILE *ferrores;
FILE *fsimbolos;

int yylex();
void yyerror(const char *s);

#define INDENT "    "
int indent_level = 0;

typedef enum { KIND_VAR, KIND_FUNCTION, KIND_MAIN, KIND_PARAM } SymbolKind;

typedef struct Symbol {
    char *id;
    char *type;
    SymbolKind kind;
    int line;
    struct Symbol *next;
} Symbol;

Symbol *symbol_table_head = NULL;

void insert_symbol(char *id, char *type, SymbolKind kind, int line) {
    Symbol *current = symbol_table_head;
    while (current != NULL) {
        if (strcmp(current->id, id) == 0) {
            fprintf(ferrores, "ERROR SEMÁNTICO (Línea %d): Símbolo '%s' ya declarado en línea %d.\n",
                    line, id, current->line);
            return;
        }
        current = current->next;
    }

    Symbol *new_symbol = (Symbol *)malloc(sizeof(Symbol));
    if (!new_symbol) return;
    new_symbol->id = strdup(id);
    new_symbol->type = strdup(type);
    new_symbol->kind = kind;
    new_symbol->line = line;
    new_symbol->next = symbol_table_head;
    symbol_table_head = new_symbol;
}

void dump_symbol_table() {
    fprintf(fsimbolos, "LÍNEA\tIDENTIFICADOR\tTIPO\n");
    fprintf(fsimbolos, "-----\t-------------\t----\n");
    Symbol *current = symbol_table_head;
    while (current != NULL) {
        const char *kind_str;
        switch (current->kind) {
            case KIND_VAR: kind_str = "VARIABLE"; break;
            case KIND_FUNCTION: kind_str = "FUNCIÓN"; break;
            case KIND_MAIN: kind_str = "MAIN"; break;
            case KIND_PARAM: kind_str = "PARÁMETRO"; break;
            default: kind_str = "DESCONOCIDO";
        }
        fprintf(fsimbolos, "%d\t%s\t\t%s\n", current->line, current->id, kind_str);
        current = current->next;
    }
}

void free_symbol_table() {
    Symbol *current = symbol_table_head;
    Symbol *next;
    while (current != NULL) {
        next = current->next;
        free(current->id);
        free(current->type);
        free(current);
        current = next;
    }
}

char* indent() {
    char *buf = malloc(indent_level * strlen(INDENT) + 1);
    buf[0] = '\0';
    for(int i = 0; i < indent_level; i++)
        strcat(buf, INDENT);
    return buf;
}

char* indent_lines(const char *s) {
    if (!s) return strdup("");
    size_t indent_len = indent_level * strlen(INDENT);
    size_t s_len = strlen(s);
    char *buf = malloc(s_len + (s_len / 5) * indent_len + indent_len + 1);
    if (!buf) return strdup("");
    buf[0] = '\0';
    
    char *copy = strdup(s);
    char *line = strtok(copy, "\n");
    char *current_indent = indent();

    while (line) {
        strcat(buf, current_indent);
        strcat(buf, line);
        strcat(buf, "\n");
        line = strtok(NULL, "\n");
    }
    free(current_indent);
    free(copy);
    return buf;
}

void free_str(char *s) { if (s) free(s); }

char* concat_strings(const char *a, const char *b) {
    if (!a) a = "";
    if (!b) b = "";
    size_t n = strlen(a) + strlen(b) + 1;
    char *r = malloc(n);
    if (!r) return strdup("");
    strcpy(r, a);
    strcat(r, b);
    return r;
}

char* dupfmt(const char *fmt, ...) {
    va_list ap;
    va_start(ap, fmt);
    int needed = vsnprintf(NULL, 0, fmt, ap);
    va_end(ap);
    char *buf = malloc(needed + 1);
    if (!buf) return strdup("");
    va_start(ap, fmt);
    vsnprintf(buf, needed + 1, fmt, ap);
    va_end(ap);
    return buf;
}
%}

%union {
    char* str;
    int num;
}

%token <str> ID NUM STRING CARACTER MAIN_ID FORMAT_SPEC
%token INT FLOAT CHAR VOID DOUBLE BOOL STRING_TYPE
%token IF ELSE WHILE FOR DO BREAK PRINTF SCANF RETURN CONTINUE
%token EQ NEQ LEQ GEQ LT GT MQ MEQ
%token ASSIGN PLUS MINUS MULT DIV MOD AND OR NOT INC DEC
%token SEMICOLON COMMA LPAREN RPAREN LBRACE RBRACE LBRACKET RBRACKET AMPERSAND

%type <str> programa funciones funcion tipo parametro_list parametro stmts stmt else_stmt arg_list
%type <str> expression logic rel add mult unary factor for_init for_update main_func
%type <str> lista_ids expression_list var_list init_list

%right ASSIGN
%left OR
%left AND
%nonassoc EQ NEQ
%nonassoc LT GT LEQ GEQ
%left PLUS MINUS
%left MULT DIV MOD
%right NOT
%left INC DEC

%%

programa:
    funciones main_func
    {
        fprintf(ftrad, "%s%s\nif __name__ == '__main__':\n    main()\n", $1, $2);
        free_str($1); free_str($2);
    }
    ;

main_func:
    tipo MAIN_ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE
    {
        insert_symbol($2, $1, KIND_MAIN, yylineno);
        indent_level = 1;
        char *func_body = indent_lines($7);
        indent_level = 0;
        fprintf(ftrad, "def main():\n%s\n", func_body);
        $$ = strdup("");
        free_str($7); free(func_body); free_str($1); free_str($2); free_str($4);
    }
    | INT MAIN_ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE
    {
        insert_symbol($2, "int", KIND_MAIN, yylineno);
        indent_level = 1;
        char *func_body = indent_lines($7);
        indent_level = 0;
        fprintf(ftrad, "def main():\n%s\n", func_body);
        $$ = strdup("");
        free_str($7); free(func_body); free_str($2); free_str($4);
    }
    ;

funciones:
      /* vacío */ { $$ = strdup(""); }
    | funciones funcion { $$ = concat_strings($1, $2); free_str($1); free_str($2); }
    ;

funcion:
    tipo ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE
    {
        insert_symbol($2, $1, KIND_FUNCTION, yylineno);
        indent_level = 1;
        char *func_body = indent_lines($7);
        indent_level = 0;
        fprintf(ftrad, "def %s(%s):\n%s\n", $2, $4[0] ? $4 : "", func_body);
        $$ = strdup("");
        free_str($1); free_str($2); free_str($4); free_str($7); free(func_body);
    }
    | VOID ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE
    {
        insert_symbol($2, "void", KIND_FUNCTION, yylineno);
        indent_level = 1;
        char *func_body = indent_lines($7);
        indent_level = 0;
        fprintf(ftrad, "def %s(%s):\n%s\n", $2, $4[0] ? $4 : "", func_body);
        $$ = strdup("");
        free_str($2); free_str($4); free_str($7); free(func_body);
    }
    ;

parametro_list:
      /* vacío */ { $$ = strdup(""); }
    | parametro { $$ = $1; }
    | parametro_list COMMA parametro
    {
        char *buf = malloc(strlen($1) + strlen($3) + 3);
        sprintf(buf, "%s, %s", $1, $3);
        $$ = buf;
        free_str($1); free_str($3);
    }
    ;

parametro:
    tipo ID
    {
        insert_symbol($2, $1, KIND_PARAM, yylineno);
        $$ = strdup($2);
        free_str($1); free_str($2);
    }
    | tipo ID LBRACKET RBRACKET
    {
        insert_symbol($2, dupfmt("%s[]", $1), KIND_PARAM, yylineno);
        $$ = strdup($2);
        free_str($1); free_str($2);
    }
    | tipo ID LBRACKET expression RBRACKET 
    {
        insert_symbol($2, dupfmt("%s[]", $1), KIND_PARAM, yylineno);
        $$ = strdup($2);
        free_str($1); free_str($2); free_str($4);
    }
    ;

arg_list:
      /* vacío */ { $$ = strdup(""); }
    | expression { $$ = $1; }
    | arg_list COMMA expression
    {
        char *buf = malloc(strlen($1) + strlen($3) + 3);
        sprintf(buf, "%s, %s", $1, $3);
        $$ = buf;
        free_str($1); free_str($3);
    }
    ;

stmts:
      /* vacío */ { $$ = strdup(""); }
    | stmts stmt { char *buf = malloc(strlen($1) + strlen($2) + 1); sprintf(buf, "%s%s", $1, $2); $$ = buf; free_str($1); free_str($2); }
    ;

stmt:
    ID LPAREN arg_list RPAREN SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + strlen($3) + 10);
        sprintf(buf, "%s%s(%s)\n", ind, $1, $3);
        $$ = buf;
        free_str($1); free_str($3); free(ind);
    }
    | tipo ID ASSIGN expression SEMICOLON
    {
        insert_symbol($2, $1, KIND_VAR, yylineno);
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($2) + strlen($4) + 10);
        sprintf(buf, "%s%s = %s\n", ind, $2, $4);
        $$ = buf;
        free_str($1); free_str($2); free_str($4); free(ind);
    }
    | tipo lista_ids SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($2) + 20);
        sprintf(buf, "%s%s = None\n", ind, $2);
        $$ = buf;
        free_str($1); free_str($2); free(ind);
    }
    | ID ASSIGN expression SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + strlen($3) + 10);
        sprintf(buf, "%s%s = %s\n", ind, $1, $3);
        $$ = buf;
        free_str($1); free_str($3); free(ind);
    }
    | PRINTF LPAREN arg_list RPAREN SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($3) + 20);
        sprintf(buf, "%sprint(%s)\n", ind, $3);
        $$ = buf;
        free_str($3); free(ind);
    }
    | SCANF LPAREN STRING COMMA AMPERSAND ID RPAREN SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($6) + 50);
        sprintf(buf, "%s%s = input()  # scanf traducido\n", ind, $6);
        $$ = buf;
        free_str($3); free_str($6); free(ind);
    }
    | SCANF LPAREN arg_list RPAREN SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 100);
        sprintf(buf, "%s# scanf() no completamente soportado - usar input()\n", ind);
        $$ = buf;
        free_str($3); free(ind);
    }
    | RETURN expression_list SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($2) + 20);
        sprintf(buf, "%sreturn %s\n", ind, $2);
        $$ = buf;
        free_str($2); free(ind);
    }
    | RETURN SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 10);
        sprintf(buf, "%sreturn\n", ind);
        $$ = buf;
        free(ind);
    }
    | IF LPAREN expression RPAREN LBRACE stmts RBRACE else_stmt
    {
        char *ind = indent();
        indent_level++;
        char *if_body = indent_lines($6);
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen($3) + strlen(if_body) + strlen($8) + 50);
        sprintf(buf, "%sif %s:\n%s%s", ind, $3, if_body, $8);
        $$ = buf;
        free_str($3); free_str($6); free_str($8); free(ind); free(if_body);
    }
    | WHILE LPAREN expression RPAREN LBRACE stmts RBRACE
    {
        char *ind = indent();
        indent_level++;
        char *while_body = indent_lines($6);
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen($3) + strlen(while_body) + 30);
        sprintf(buf, "%swhile %s:\n%s", ind, $3, while_body);
        $$ = buf;
        free_str($3); free_str($6); free(ind); free(while_body);
    }
    | FOR LPAREN for_init SEMICOLON expression SEMICOLON for_update RPAREN LBRACE stmts RBRACE
    {
        char *ind = indent();
        indent_level++;
        char *for_body = indent_lines($10);
        char *update_line = indent_lines($7);
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen($3) + strlen($5) + strlen(for_body) + strlen(update_line) + 100);
        sprintf(buf, "%s%s\n%swhile %s:\n%s%s", ind, $3, ind, $5, for_body, update_line);
        $$ = buf;
        free_str($3); free_str($5); free_str($7); free_str($10); free(ind); free(for_body); free(update_line);
    }
    | DO LBRACE stmts RBRACE WHILE LPAREN expression RPAREN SEMICOLON
    {
        char *ind = indent();
        indent_level++;
        char *do_body = indent_lines($3);
        char *cond_ind = indent();
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen(do_body) + strlen($7) + strlen(cond_ind) + 100);
        sprintf(buf, "%swhile True:\n%s%sif not (%s):\n%s    break\n", ind, do_body, cond_ind, $7, cond_ind);
        $$ = buf;
        free_str($3); free_str($7); free(ind); free(do_body); free(cond_ind);
    }
    | BREAK SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 10);
        sprintf(buf, "%sbreak\n", ind);
        $$ = buf;
        free(ind);
    }
    | CONTINUE SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 15);
        sprintf(buf, "%scontinue\n", ind);
        $$ = buf;
        free(ind);
    }
    | LBRACE stmts RBRACE { $$ = $2; }
    | ID INC SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + 20);
        sprintf(buf, "%s%s += 1\n", ind, $1);
        $$ = buf;
        free_str($1); free(ind);
    }
    | ID DEC SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + 20);
        sprintf(buf, "%s%s -= 1\n", ind, $1);
        $$ = buf;
        free_str($1); free(ind);
    }
    | factor ASSIGN expression SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + strlen($3) + 10);
        sprintf(buf, "%s%s = %s\n", ind, $1, $3);
        $$ = buf;
        free_str($1); free_str($3); free(ind);
    }
    | tipo var_list SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($2) + 20);
        sprintf(buf, "%s%s\n", ind, $2);
        $$ = buf;
        free_str($1); free_str($2); free(ind);
    }
    | tipo ID LBRACKET NUM RBRACKET ASSIGN LBRACE init_list RBRACE SEMICOLON
    {
        insert_symbol($2, dupfmt("%s[]", $1), KIND_VAR, yylineno);
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($2) + strlen($8) + 20);
        sprintf(buf, "%s%s = [%s]\n", ind, $2, $8);
        $$ = buf;
        free_str($1); free_str($2); free_str($4); free_str($8); free(ind);
    }
    | ID MQ expression SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + strlen($3) + 20);
        sprintf(buf, "%s%s += %s\n", ind, $1, $3);
        $$ = buf;
        free_str($1); free_str($3); free(ind);
    }
    | ID MEQ expression SEMICOLON
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen($1) + strlen($3) + 20);
        sprintf(buf, "%s%s -= %s\n", ind, $1, $3);
        $$ = buf;
        free_str($1); free_str($3); free(ind);
    }
    ;
init_list:
      expression { $$ = $1; }
    | init_list COMMA expression { char *buf = malloc(strlen($1) + strlen($3) + 3); sprintf(buf, "%s, %s", $1, $3); $$ = buf; free_str($1); free_str($3); }
    ;

var_list:
      ID
    {
        insert_symbol($1, "unknown", KIND_VAR, yylineno);
        char *buf = malloc(strlen($1) + 10);
        sprintf(buf, "%s = None", $1);
        $$ = buf;
        free_str($1);
    }
    | ID LBRACKET NUM RBRACKET
    {
        insert_symbol($1, "array", KIND_VAR, yylineno);
        char *buf = malloc(strlen($1) + strlen($3) + 20);
        sprintf(buf, "%s = [None] * %s", $1, $3);
        $$ = buf;
        free_str($1); free_str($3);
    }
    | var_list COMMA ID
    {
        insert_symbol($3, "unknown", KIND_VAR, yylineno);
        char *buf = malloc(strlen($1) + strlen($3) + 15);
        sprintf(buf, "%s\n%s = None", $1, $3);
        $$ = buf;
        free_str($1); free_str($3);
    }
    ;

expression_list:
      expression
    | expression_list COMMA expression { char *buf = malloc(strlen($1) + strlen($3) + 3); sprintf(buf, "%s, %s", $1, $3); free_str($1); free_str($3); $$ = buf; }
    ;

lista_ids:
      ID { insert_symbol($1, "unknown", KIND_VAR, yylineno); $$ = strdup($1); free_str($1); }
    | lista_ids COMMA ID { insert_symbol($3, "unknown", KIND_VAR, yylineno); char *buf = malloc(strlen($1) + strlen($3) + 15); sprintf(buf, "%s\n%s = None", $1, $3); $$ = buf; free_str($1); free_str($3); }
    ;

else_stmt:
      /* vacío */ { $$ = strdup(""); }
    | ELSE LBRACE stmts RBRACE
    {
        char *ind = indent();
        indent_level++;
        char *else_body = indent_lines($3);
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen(else_body) + 20);
        sprintf(buf, "%selse:\n%s", ind, else_body);
        $$ = buf;
        free_str($3); free(ind); free(else_body);
    }
    ;

for_init:
      tipo ID ASSIGN expression { insert_symbol($2, $1, KIND_VAR, yylineno); $$ = dupfmt("%s = %s", $2, $4); free_str($1); free_str($2); free_str($4); }
    | ID ASSIGN expression { $$ = dupfmt("%s = %s", $1, $3); free_str($1); free_str($3); }
    | /* vacío */ { $$ = strdup(""); }
    ;

for_update:
      ID INC { $$ = dupfmt("%s += 1", $1); free_str($1); }
    | ID DEC { $$ = dupfmt("%s -= 1", $1); free_str($1); }
    | ID ASSIGN expression { $$ = dupfmt("%s = %s", $1, $3); free_str($1); free_str($3); }
    | /* vacío */ { $$ = strdup(""); }
    ;

expression:
      logic { $$ = $1; }
    | expression OR logic { char *buf = malloc(strlen($1) + strlen($3) + 7); sprintf(buf, "%s or %s", $1, $3); $$ = buf; free_str($1); free_str($3); }
    ;

logic:
      rel { $$ = $1; }
    | logic AND rel { char *buf = malloc(strlen($1) + strlen($3) + 8); sprintf(buf, "%s and %s", $1, $3); $$ = buf; free_str($1); free_str($3); }
    ;

rel:
      add { $$ = $1; }
    | add EQ add { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s == %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | add NEQ add { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s != %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | add LT add { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s < %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | add GT add { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s > %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | add LEQ add { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s <= %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | add GEQ add { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s >= %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    ;

add:
      mult { $$ = $1; }
    | add PLUS mult { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s + %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | add MINUS mult { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s - %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    ;

mult:
      unary { $$ = $1; }
    | mult MULT unary { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s * %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | mult DIV unary { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s / %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    | mult MOD unary { char *b = malloc(strlen($1) + strlen($3) + 6); sprintf(b, "%s %% %s", $1, $3); $$ = b; free_str($1); free_str($3); }
    ;

unary:
      factor { $$ = $1; }
    | NOT unary { char *b = malloc(strlen($2) + 6); sprintf(b, "not %s", $2); $$ = b; free_str($2); }
    | INC ID { char *buf = malloc(strlen($2) + 20); sprintf(buf, "%s + 1", $2); $$ = buf; free_str($2); }
    | DEC ID { char *buf = malloc(strlen($2) + 20); sprintf(buf, "%s - 1", $2); $$ = buf; free_str($2); }
    ;

factor:
      NUM { $$ = strdup($1); free_str($1); }
    | ID { $$ = strdup($1); free_str($1); }
    | STRING { $$ = strdup($1); free_str($1); }
    | CARACTER { $$ = strdup($1); free_str($1); }
    | ID LPAREN arg_list RPAREN { char *buf = malloc(strlen($1) + strlen($3) + 10); sprintf(buf, "%s(%s)", $1, $3); $$ = buf; free_str($1); free_str($3); }
    | LPAREN expression RPAREN { char *b = malloc(strlen($2) + 3); sprintf(b, "(%s)", $2); $$ = b; free_str($2); }
    | ID LBRACKET expression RBRACKET { char *buf = malloc(strlen($1) + strlen($3) + 4); sprintf(buf, "%s[%s]", $1, $3); $$ = buf; free_str($1); free_str($3); }
    ;

tipo:
      INT { $$ = strdup("int"); }
    | FLOAT { $$ = strdup("float"); }
    | CHAR { $$ = strdup("char"); }
    | VOID { $$ = strdup("void"); }
    | DOUBLE { $$ = strdup("double"); }
    | BOOL { $$ = strdup("bool"); }
    | STRING_TYPE { $$ = strdup("str"); }
    ;

%%

void yyerror(const char *s) {
    if (ferrores) fprintf(ferrores, "ERROR SINTÁCTICO: %s (línea %d)\n", s, yylineno);
    else fprintf(stderr, "ERROR SINTÁCTICO: %s (línea %d)\n", s, yylineno);
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        printf("Error: No se proporcionó archivo de entrada.\n");
        printf("Uso: %s <archivo.c>\n", argv[0]);
        return 1;
    }

    yyin = fopen(argv[1], "r");
    if (!yyin) {
        printf("Error: No se pudo abrir el archivo %s\n", argv[1]);
        return 1;
    }

    ftokens = fopen("src/persistencia/txt/tokens.txt", "w");
    ferrores = fopen("src/persistencia/txt/errores.txt", "w");
    ftrad = fopen("src/persistencia/txt/traduccion.txt", "w");
    fsimbolos = fopen("src/persistencia/txt/simbolos.txt", "w");

    if (!ftokens || !ferrores || !ftrad || !fsimbolos) {
        fprintf(stderr, "Error al abrir archivos de salida.\n");
        return 1;
    }

    fprintf(ftokens, "");
    fprintf(ftokens, "LÍNEA\tLEXEMA\t\tTIPO\n");
    fprintf(ftokens, "-----\t------\t\t----\n");
    fprintf(ferrores, "");
    fprintf(ftrad, "");

    yyparse();

    dump_symbol_table();
    free_symbol_table();

    fclose(ftokens);
    fclose(ferrores);
    fclose(ftrad);
    fclose(fsimbolos);
    fclose(yyin);

    printf("Compilación completada.\n");
    printf("Archivos generados:\n");
    printf("  - src/persistencia/txt/tokens.txt\n");
    printf("  - src/persistencia/txt/errores.txt\n");
    printf("  - src/persistencia/txt/traduccion.txt\n");
    printf("  - src/persistencia/txt/simbolos.txt\n");

    return 0;
}