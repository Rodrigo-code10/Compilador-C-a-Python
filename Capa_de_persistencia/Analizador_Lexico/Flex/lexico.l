%option noyywrap
%{
/*
Proyecto de entrada al generador Flex
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct tabla{
	char nombre[20];
	int id;
	struct tabla * sig;
}tablaSimb;

tablaSimb *tSimb, *nuevo, *temp;
FILE *tiraTokens=NULL, *errores=NULL,*simbolos=NULL;

int  numLinea=1;
	int numid=0;
void escribirTiraTokens(char token[]);
void escribirError();
void escribirTsimbolos();

void insertar(tablaSimb **tSimb,tablaSimb *nuevo);
tablaSimb * buscar (tablaSimb *tSimb, char nombre[]);
void imprimir(tablaSimb *tSimb);
%}
/*
hay que revisar los literal
*/
letra			[a-zA-Z]
digito			[0-9]
identificador	{letra}({letra}|{digito})*
nint 			{digito}+
nfloat			{digito}+(\.{digito}+)?
/* \"(\\.|[^\\"])*\" */
literal_cadena	\"([^\"\\\n]|\\.)*\"	

/* se quita el asterisco para que solo acepte un caracter \'(\\.|[^\\'])\'*/
literal_caracter    \'([^\'\\\n]|\\.)\'


%%

{literal_cadena}		{printf("%-15d%-20s%-10s\n",numLinea, yytext, "literal_cadena");
				escribirTiraTokens("literal_cadena");}
{literal_caracter}		{printf("%-15d%-20s%-10s\n",numLinea, yytext, "literal_caracter");
				escribirTiraTokens("literal_caracter");}
				
\"([^\"\\\n]|\\.)*$ {
    escribirError();
}

\'([^\'\\\n]|\\.)*$ {
   escribirError();
}
				

"/*"([^*]|\*+[^*/])*\*+"/"   {
                                for(int i=0; yytext[i] != '\0'; i++){
                                    if(yytext[i] == '\n')
                                        numLinea++;
                                }
                             }
							 


"++"  {printf("%-10d%-20s%-10s\n", numLinea, yytext, "++");
        escribirTiraTokens("++");}
		
"+="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "+=");
        escribirTiraTokens("+="); }
		
"+"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "+");
        escribirTiraTokens("+"); }		
		
"--"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "--");
        escribirTiraTokens("--"); }
		
"-="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "-=");
        escribirTiraTokens("-="); }
		
"->"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "->");
        escribirTiraTokens("->"); }		
		
"-"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "-");
        escribirTiraTokens("-"); }				
		
"**"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "**");
        escribirTiraTokens("**"); }
		
"*="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "*=");
        escribirTiraTokens("*="); }	
		
"*"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "*");
        escribirTiraTokens("*"); }		
		
"/="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "/=");
        escribirTiraTokens("/="); }

"/"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "/");
        escribirTiraTokens("/"); }		
		
"%="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "%=");
        escribirTiraTokens("%="); }

"%"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "%");
        escribirTiraTokens("%"); }			
		
		
"=="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "==");
        escribirTiraTokens("=="); }


"="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "=");
        escribirTiraTokens("="); }

"<<="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "<<=");
        escribirTiraTokens("<<="); }
		
"<="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "<=");
        escribirTiraTokens("<="); }
		
"<"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "<");
        escribirTiraTokens("<"); }
		
">>="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, ">>=");
        escribirTiraTokens(">>="); }
		
">="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, ">=");
        escribirTiraTokens(">="); }
		
">"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, ">");
        escribirTiraTokens(">"); }
		
"!="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "!=");
        escribirTiraTokens("!="); }

"!"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "!");
        escribirTiraTokens("!"); }
		
[:]	  {printf("%-10d%-20s%-10s\n",numLinea, yytext, ":");
		escribirTiraTokens(":");}		
		
"&&"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "&&");
        escribirTiraTokens("&&"); }

"&="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "&=");
        escribirTiraTokens("&="); }

"&"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "&");
        escribirTiraTokens("&"); }

"||"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "||");
        escribirTiraTokens("||"); }

"|="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "|=");
        escribirTiraTokens("|="); }
		
"|"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "|");
        escribirTiraTokens("|"); }		

"^="  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "^=");
        escribirTiraTokens("^="); }
		
"^"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "^");
        escribirTiraTokens("^"); }

"~"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "~");
        escribirTiraTokens("~"); }
		
"$"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "$");
        escribirTiraTokens("$"); }		

"_"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "_");
        escribirTiraTokens("_"); }
		
"?"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "?");
        escribirTiraTokens("?"); }		
		
"#"  { printf("%-10d%-20s%-10s\n", numLinea, yytext, "#");
        escribirTiraTokens("#"); }	
		
[áéíóúÁÉÍÓÚñÑ] {escribirError();}

"@" {escribirError();}


[\n]			++numLinea;
"float"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "float");
				escribirTiraTokens("float");}  
				
"int"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "int");
				escribirTiraTokens("int");} 

"char"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "char");
				escribirTiraTokens("char");} 

"short"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "short");
				escribirTiraTokens("short");}  
				
"long"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "long");
				escribirTiraTokens("long");} 

"double"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "double");
				escribirTiraTokens("double");} 	

"signed"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "signed");
				escribirTiraTokens("signed");} 

"unsigned"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "unsigned");
				escribirTiraTokens("unsigned");} 	

"struct"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "struct");
				escribirTiraTokens("struct");}

"union"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "union");
				escribirTiraTokens("union");}
				
"enum"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "enum");
				escribirTiraTokens("enum");}
			
"main"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "main");
				escribirTiraTokens("main");} 
				
"printf"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "printf");
				escribirTiraTokens("printf");}

"scanf"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "scanf");
				escribirTiraTokens("scanf");}
				
"return"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "return");
				escribirTiraTokens("return");} 
				
"if"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "if");
				escribirTiraTokens("if");}
				
"else"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "else");
				escribirTiraTokens("else");}
				
"switch"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "switch");
				escribirTiraTokens("switch");}
				
"case"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "case");
				escribirTiraTokens("case");}
				
"default"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "default");
				escribirTiraTokens("default");}
				
"for"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "for");
				escribirTiraTokens("for");} 	

"while"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "while");
				escribirTiraTokens("while");}
				
"do"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "do");
				escribirTiraTokens("do");}
				
"break"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "break");
				escribirTiraTokens("break");}
				
"continue"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "continue");
				escribirTiraTokens("continue");}
				
"true"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "true");
				escribirTiraTokens("true");}
				
"false"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "false");
				escribirTiraTokens("false");}
				
"goto"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "goto");
				escribirTiraTokens("goto");}
				
"sizeof"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "sizeof");
				escribirTiraTokens("sizeof");}
				
"volatile"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "volatile");
				escribirTiraTokens("volatile");}
				
"malloc"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "malloc");
				escribirTiraTokens("malloc");}

"auto"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "auto");
				escribirTiraTokens("auto");}

"register"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "register");
				escribirTiraTokens("register");}
				
"static"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "static");
				escribirTiraTokens("static");}
				
"extern"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "extern");
				escribirTiraTokens("extern");}
				
"typedef"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "typedef");
				escribirTiraTokens("typedef");}
				
"const"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "const");
				escribirTiraTokens("const");}
				
"restrict"		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "restrict");
				escribirTiraTokens("restrict");}
				
"void"			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "void");
				escribirTiraTokens("void");}
				
"["				{printf("%-10d%-20s%-10s\n",numLinea, yytext, "[");
				escribirTiraTokens("[");}  

"]"				{printf("%-10d%-20s%-10s\n",numLinea, yytext, "]");
				escribirTiraTokens("]");}				
				
"("				{printf("%-10d%-20s%-10s\n",numLinea, yytext, "(");
				escribirTiraTokens("(");}  
				
")"				{printf("%-10d%-20s%-10s\n",numLinea, yytext, ")");
				escribirTiraTokens(")");}
								
"{"				{printf("%-10d%-20s%-10s\n",numLinea, yytext, "{");
				escribirTiraTokens("{");}  
				
"}"				{printf("%-10d%-20s%-10s\n",numLinea, yytext, "}");
				escribirTiraTokens("}");}
			
{identificador} { 
			char buffer[200]; // buffer temporal 
			sprintf(buffer, "id.%s", yytext); 
			printf("%-10d%-20s%-10s\n", numLinea, yytext, buffer); 
			escribirTiraTokens(buffer); temp = buscar(tSimb, yytext); 
			if(temp == NULL)
				{ nuevo = (tablaSimb *)malloc(sizeof(tablaSimb)); 
					if(nuevo != NULL){ strcpy(nuevo->nombre, yytext); 
						numid +=1; nuevo->id = numid;  // asigna número secuencial 
						insertar(&tSimb, nuevo); } 
				}
			}

				
{nint}			{printf("%-10d%-20s%-10s\n",numLinea, yytext, "nint");
				escribirTiraTokens("nint");}
				
{nfloat}		{printf("%-10d%-20s%-10s\n",numLinea, yytext, "nfloat");
				escribirTiraTokens("nfloat");}
				
[,]				{printf("%-10d%-20s%-10s\n",numLinea, yytext, ",");
				escribirTiraTokens(",");}
				
[;]				{printf("%-10d%-20s%-10s\n",numLinea, yytext, ";");
				escribirTiraTokens(";");}
				
[\t\v\f]	{/*ignorar*/}


"//".*      {/* comentario de línea */} 



[.]				{printf("%-10d%-20s%-10s\n",numLinea, yytext, ".");
				escribirTiraTokens(".");}	
%%				
int main(int argc, char* argv[]){
extern FILE *yyin;  
    if (argc < 2) {
        printf("Uso: %s <archivo_fuente.c>\n", argv[0]);
        return 1;
    }

    yyin = fopen(argv[1], "r");   // usa la ruta dada en argumentos
    tiraTokens = fopen("tiraTokens.txt", "w");
    errores = fopen("errores.txt", "w");
	simbolos = fopen("simbolos.txt", "w");
    tSimb = NULL;

    if(yyin != NULL){
        printf("%-10s%-20s%-10s\n","No. Linea","Lexema","Token");
        //fprintf(tiraTokens,"%-10s%-20s%-10s\n","No. Linea","Lexema", "Token");
        //fprintf(errores,"%-10s%-20s%-10s\n","No. Linea","Descripcion");
        yylex();
        imprimir(tSimb);
    }
    return 0;
}	

void escribirTiraTokens(char token[]){
    fprintf(tiraTokens,"%-10d%-20s%-10s\n", numLinea, yytext, token);
}

void escribirError(){
    fprintf(errores,"%-10dErrorLexico:%s\n", numLinea,yytext);
}

void insertar(tablaSimb **tSimb, tablaSimb *nuevo){
    nuevo->sig = *tSimb;
    *tSimb = nuevo;
}

tablaSimb * buscar(tablaSimb *tSimb, char nombre[]){
    while(tSimb != NULL && strcmp(nombre, tSimb->nombre))
        tSimb = tSimb->sig;
    return tSimb;
}

tablaSimb* invertir(tablaSimb* tSimb) {
    tablaSimb* prev = NULL;
    tablaSimb* curr = tSimb;
    tablaSimb* next;
    while(curr != NULL){
        next = curr->sig;
        curr->sig = prev;
        prev = curr;
        curr = next;
    }
    return prev;
}

void imprimir(tablaSimb *tSimb){
    tSimb = invertir(tSimb); // ahora el primero insertado está al inicio
    printf("\n\nTabla de simbolos\n");
    while(tSimb != NULL){
        printf("%-10d%-20s\n", tSimb->id, tSimb->nombre);
        fprintf(simbolos, "%-10d%-20s\n", tSimb->id, tSimb->nombre);
        tSimb = tSimb->sig;
    }
}

