/* A Bison parser, made by GNU Bison 3.8.2.  */

/* Bison interface for Yacc-like parsers in C

   Copyright (C) 1984, 1989-1990, 2000-2015, 2018-2021 Free Software Foundation,
   Inc.

   This program is free software: you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation, either version 3 of the License, or
   (at your option) any later version.

   This program is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   You should have received a copy of the GNU General Public License
   along with this program.  If not, see <https://www.gnu.org/licenses/>.  */

/* As a special exception, you may create a larger work that contains
   part or all of the Bison parser skeleton and distribute that work
   under terms of your choice, so long as that work isn't itself a
   parser generator using the skeleton or a modified version thereof
   as a parser skeleton.  Alternatively, if you modify or redistribute
   the parser skeleton itself, you may (at your option) remove this
   special exception, which will cause the skeleton and the resulting
   Bison output files to be licensed under the GNU General Public
   License without this special exception.

   This special exception was added by the Free Software Foundation in
   version 2.2 of Bison.  */

/* DO NOT RELY ON FEATURES THAT ARE NOT DOCUMENTED in the manual,
   especially those whose name start with YY_ or yy_.  They are
   private implementation details that can be changed or removed.  */

#ifndef YY_YY_SEMANTICO_TAB_H_INCLUDED
# define YY_YY_SEMANTICO_TAB_H_INCLUDED
/* Debug traces.  */
#ifndef YYDEBUG
# define YYDEBUG 0
#endif
#if YYDEBUG
extern int yydebug;
#endif

/* Token kinds.  */
#ifndef YYTOKENTYPE
# define YYTOKENTYPE
  enum yytokentype
  {
    YYEMPTY = -2,
    YYEOF = 0,                     /* "end of file"  */
    YYerror = 256,                 /* error  */
    YYUNDEF = 257,                 /* "invalid token"  */
    ID = 258,                      /* ID  */
    NUM = 259,                     /* NUM  */
    STRING = 260,                  /* STRING  */
    CARACTER = 261,                /* CARACTER  */
    MAIN_ID = 262,                 /* MAIN_ID  */
    FORMAT_SPEC = 263,             /* FORMAT_SPEC  */
    INT = 264,                     /* INT  */
    FLOAT = 265,                   /* FLOAT  */
    CHAR = 266,                    /* CHAR  */
    VOID = 267,                    /* VOID  */
    DOUBLE = 268,                  /* DOUBLE  */
    BOOL = 269,                    /* BOOL  */
    STRING_TYPE = 270,             /* STRING_TYPE  */
    IF = 271,                      /* IF  */
    ELSE = 272,                    /* ELSE  */
    WHILE = 273,                   /* WHILE  */
    FOR = 274,                     /* FOR  */
    DO = 275,                      /* DO  */
    BREAK = 276,                   /* BREAK  */
    PRINTF = 277,                  /* PRINTF  */
    SCANF = 278,                   /* SCANF  */
    RETURN = 279,                  /* RETURN  */
    CONTINUE = 280,                /* CONTINUE  */
    EQ = 281,                      /* EQ  */
    NEQ = 282,                     /* NEQ  */
    LEQ = 283,                     /* LEQ  */
    GEQ = 284,                     /* GEQ  */
    LT = 285,                      /* LT  */
    GT = 286,                      /* GT  */
    MQ = 287,                      /* MQ  */
    MEQ = 288,                     /* MEQ  */
    ASSIGN = 289,                  /* ASSIGN  */
    PLUS = 290,                    /* PLUS  */
    MINUS = 291,                   /* MINUS  */
    MULT = 292,                    /* MULT  */
    DIV = 293,                     /* DIV  */
    MOD = 294,                     /* MOD  */
    AND = 295,                     /* AND  */
    OR = 296,                      /* OR  */
    NOT = 297,                     /* NOT  */
    INC = 298,                     /* INC  */
    DEC = 299,                     /* DEC  */
    SEMICOLON = 300,               /* SEMICOLON  */
    COMMA = 301,                   /* COMMA  */
    LPAREN = 302,                  /* LPAREN  */
    RPAREN = 303,                  /* RPAREN  */
    LBRACE = 304,                  /* LBRACE  */
    RBRACE = 305,                  /* RBRACE  */
    LBRACKET = 306,                /* LBRACKET  */
    RBRACKET = 307,                /* RBRACKET  */
    AMPERSAND = 308                /* AMPERSAND  */
  };
  typedef enum yytokentype yytoken_kind_t;
#endif

/* Value type.  */
#if ! defined YYSTYPE && ! defined YYSTYPE_IS_DECLARED
union YYSTYPE
{
#line 146 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"

    char* str;
    int num;

#line 122 "semantico.tab.h"

};
typedef union YYSTYPE YYSTYPE;
# define YYSTYPE_IS_TRIVIAL 1
# define YYSTYPE_IS_DECLARED 1
#endif


extern YYSTYPE yylval;


int yyparse (void);


#endif /* !YY_YY_SEMANTICO_TAB_H_INCLUDED  */
