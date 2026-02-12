/*
 * lexico.l - Analizador léxico adaptado para C completo
 */
%option noyywrap
%option yylineno

%{
#include "semantico.tab.h"
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

extern FILE *ftokens;
extern FILE *ferrores;

void guardarToken(const char* tipo, const char* lexema) {
    if (ftokens) {
        fprintf(ftokens, "%d\t%s\t\t%s\n", yylineno, lexema, tipo);
    }
}

char* procesarCadena(const char* s) {
    char* tmp = strdup(s);
    char* p = tmp;
    char* q = tmp;
    while (*p) {
        if (*p == '\\' && (*(p+1) == '\n' || *(p+1) == '\r')) {
            p += 2;
        } else {
            *q++ = *p++;
        }
    }
    *q = '\0';
    return tmp;
}
%}

DIGITO      [0-9]
NUM         {DIGITO}+(\.{DIGITO}+)?([eE][+-]?{DIGITO}+)?
ID          [a-zA-Z_][a-zA-Z0-9_]*
ESPACIO     [ \t\r\n]+
CHARLIT     \'(\\.|[^\\\'\n])\'
CADENA      \"([^\\\"\n]|\\.|\\\n)*\"

%%

"//".*                                  { /* comentario linea */ }
"/*"([^*]|\*+[^*/])*"*"+"/"             { /* comentario bloque */ }

"#include"[ \t]*"<"[^>]+">"             { /* ignorar includes de sistema */ }
"#include"[ \t]*"\""[^\"]+"\""          { /* ignorar includes locales */ }
"#define".*                             { /* ignorar defines */ }
"#pragma".*                             { /* ignorar pragmas */ }
"#ifndef".*                             { /* ignorar ifndef */ }
"#ifdef".*                              { /* ignorar ifdef */ }
"#endif".*                              { /* ignorar endif */ }
"#if".*                                 { /* ignorar if */ }
"#else".*                               { /* ignorar else */ }

"main"   { yylval.str = strdup(yytext); guardarToken("MAIN", yytext); return MAIN_ID; }

"int"                       { guardarToken("INT", yytext); return INT; }
"float"                     { guardarToken("FLOAT", yytext); return FLOAT; }
"char"                      { guardarToken("CHAR", yytext); return CHAR; }
"void"                      { guardarToken("VOID", yytext); return VOID; }
"double"                    { guardarToken("DOUBLE", yytext); return DOUBLE; }
"bool"                      { guardarToken("BOOL", yytext); return BOOL; }
"string"                    { guardarToken("STRING_TYPE", yytext); return STRING_TYPE; }

"if"                        { guardarToken("IF", yytext); return IF; }
"else"                      { guardarToken("ELSE", yytext); return ELSE; }
"while"                     { guardarToken("WHILE", yytext); return WHILE; }
"for"                       { guardarToken("FOR", yytext); return FOR; }
"return"                    { guardarToken("RETURN", yytext); return RETURN; }
"printf"                    { guardarToken("PRINTF", yytext); return PRINTF; }
"scanf"                     { guardarToken("SCANF", yytext); return SCANF; }
"do"                        { guardarToken("DO", yytext); return DO;}
"break"                     { guardarToken("BREAK", yytext); return BREAK; }
"continue"                  { guardarToken("CONTINUE", yytext); return CONTINUE; }

"=="                        { guardarToken("EQ", yytext); return EQ; }
"+="                        { guardarToken("MQ", yytext); return MQ; }
"-="                        { guardarToken("MEQ", yytext); return MEQ; }
"!="                        { guardarToken("NEQ", yytext); return NEQ; }
"<="                        { guardarToken("LEQ", yytext); return LEQ; }
">="                        { guardarToken("GEQ", yytext); return GEQ; }
"&&"                        { guardarToken("AND", yytext); return AND; }
"||"                        { guardarToken("OR", yytext); return OR; }
"!"                         { guardarToken("NOT", yytext); return NOT; }
"<"                         { guardarToken("LT", yytext); return LT; }
">"                         { guardarToken("GT", yytext); return GT; }

"&"                         { guardarToken("AMPERSAND", yytext); return AMPERSAND; }
"%d"                        { guardarToken("FORMAT_INT", yytext); yylval.str = strdup(yytext); return FORMAT_SPEC; }
"%f"                        { guardarToken("FORMAT_FLOAT", yytext); yylval.str = strdup(yytext); return FORMAT_SPEC; }
"%c"                        { guardarToken("FORMAT_CHAR", yytext); yylval.str = strdup(yytext); return FORMAT_SPEC; }
"%s"                        { guardarToken("FORMAT_STRING", yytext); yylval.str = strdup(yytext); return FORMAT_SPEC; }
"%lf"                       { guardarToken("FORMAT_DOUBLE", yytext); yylval.str = strdup(yytext); return FORMAT_SPEC; }

"="                         { guardarToken("ASSIGN", yytext); return ASSIGN; }
";"                         { guardarToken("SEMICOLON", yytext); return SEMICOLON; }
","                         { guardarToken("COMMA", yytext); return COMMA; }
"("                         { guardarToken("LPAREN", yytext); return LPAREN; }
")"                         { guardarToken("RPAREN", yytext); return RPAREN; }
"{"                         { guardarToken("LBRACE", yytext); return LBRACE; }
"}"                         { guardarToken("RBRACE", yytext); return RBRACE; }
"["                         { guardarToken("LBRACKET", yytext); return LBRACKET; }
"]"                         { guardarToken("RBRACKET", yytext); return RBRACKET; }

"++"                        { guardarToken("INC", yytext); return INC; }
"--"                        { guardarToken("DEC", yytext); return DEC; }
"+"                         { guardarToken("PLUS", yytext); return PLUS; }
"-"                         { guardarToken("MINUS", yytext); return MINUS; }
"*"                         { guardarToken("MULT", yytext); return MULT; }
"/"                         { guardarToken("DIV", yytext); return DIV; }
"%"                         { guardarToken("MOD", yytext); return MOD; }

{ESPACIO}                   { /* Ignorar espacios en blanco */ }
{CHARLIT}                   { guardarToken("CARACTER", yytext); yylval.str = strdup(yytext); return CARACTER; }
{CADENA}                    { 
                                char* tmp = procesarCadena(yytext);
                                guardarToken("STRING", tmp);
                                yylval.str = tmp;
                                return STRING;
                            }

{ID}                        { guardarToken("ID", yytext); yylval.str = strdup(yytext); return ID; }
{DIGITO}+                   { guardarToken("NUM", yytext); yylval.str = strdup(yytext); return NUM; }
{NUM}                       { guardarToken("NUM", yytext); yylval.str = strdup(yytext); return NUM; }

.                           {
    if (ferrores)
        fprintf(ferrores,
        "ERROR LEXICO: caracter no reconocido '%s' en la linea %d\n",
        yytext, yylineno);
}

%%