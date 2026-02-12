/* A Bison parser, made by GNU Bison 3.8.2.  */

/* Bison implementation for Yacc-like parsers in C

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

/* C LALR(1) parser skeleton written by Richard Stallman, by
   simplifying the original so-called "semantic" parser.  */

/* DO NOT RELY ON FEATURES THAT ARE NOT DOCUMENTED in the manual,
   especially those whose name start with YY_ or yy_.  They are
   private implementation details that can be changed or removed.  */

/* All symbols defined below should begin with yy or YY, to avoid
   infringing on user name space.  This should be done even for local
   variables, as they might otherwise be expanded by user macros.
   There are some unavoidable exceptions within include files to
   define necessary library symbols; they are noted "INFRINGES ON
   USER NAME SPACE" below.  */

/* Identify Bison output, and Bison version.  */
#define YYBISON 30802

/* Bison version string.  */
#define YYBISON_VERSION "3.8.2"

/* Skeleton name.  */
#define YYSKELETON_NAME "yacc.c"

/* Pure parsers.  */
#define YYPURE 0

/* Push parsers.  */
#define YYPUSH 0

/* Pull parsers.  */
#define YYPULL 1




/* First part of user prologue.  */
#line 5 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"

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

#line 212 "semantico.tab.c"

# ifndef YY_CAST
#  ifdef __cplusplus
#   define YY_CAST(Type, Val) static_cast<Type> (Val)
#   define YY_REINTERPRET_CAST(Type, Val) reinterpret_cast<Type> (Val)
#  else
#   define YY_CAST(Type, Val) ((Type) (Val))
#   define YY_REINTERPRET_CAST(Type, Val) ((Type) (Val))
#  endif
# endif
# ifndef YY_NULLPTR
#  if defined __cplusplus
#   if 201103L <= __cplusplus
#    define YY_NULLPTR nullptr
#   else
#    define YY_NULLPTR 0
#   endif
#  else
#   define YY_NULLPTR ((void*)0)
#  endif
# endif

#include "semantico.tab.h"
/* Symbol kind.  */
enum yysymbol_kind_t
{
  YYSYMBOL_YYEMPTY = -2,
  YYSYMBOL_YYEOF = 0,                      /* "end of file"  */
  YYSYMBOL_YYerror = 1,                    /* error  */
  YYSYMBOL_YYUNDEF = 2,                    /* "invalid token"  */
  YYSYMBOL_ID = 3,                         /* ID  */
  YYSYMBOL_NUM = 4,                        /* NUM  */
  YYSYMBOL_STRING = 5,                     /* STRING  */
  YYSYMBOL_CARACTER = 6,                   /* CARACTER  */
  YYSYMBOL_MAIN_ID = 7,                    /* MAIN_ID  */
  YYSYMBOL_FORMAT_SPEC = 8,                /* FORMAT_SPEC  */
  YYSYMBOL_INT = 9,                        /* INT  */
  YYSYMBOL_FLOAT = 10,                     /* FLOAT  */
  YYSYMBOL_CHAR = 11,                      /* CHAR  */
  YYSYMBOL_VOID = 12,                      /* VOID  */
  YYSYMBOL_DOUBLE = 13,                    /* DOUBLE  */
  YYSYMBOL_BOOL = 14,                      /* BOOL  */
  YYSYMBOL_STRING_TYPE = 15,               /* STRING_TYPE  */
  YYSYMBOL_IF = 16,                        /* IF  */
  YYSYMBOL_ELSE = 17,                      /* ELSE  */
  YYSYMBOL_WHILE = 18,                     /* WHILE  */
  YYSYMBOL_FOR = 19,                       /* FOR  */
  YYSYMBOL_DO = 20,                        /* DO  */
  YYSYMBOL_BREAK = 21,                     /* BREAK  */
  YYSYMBOL_PRINTF = 22,                    /* PRINTF  */
  YYSYMBOL_SCANF = 23,                     /* SCANF  */
  YYSYMBOL_RETURN = 24,                    /* RETURN  */
  YYSYMBOL_CONTINUE = 25,                  /* CONTINUE  */
  YYSYMBOL_EQ = 26,                        /* EQ  */
  YYSYMBOL_NEQ = 27,                       /* NEQ  */
  YYSYMBOL_LEQ = 28,                       /* LEQ  */
  YYSYMBOL_GEQ = 29,                       /* GEQ  */
  YYSYMBOL_LT = 30,                        /* LT  */
  YYSYMBOL_GT = 31,                        /* GT  */
  YYSYMBOL_MQ = 32,                        /* MQ  */
  YYSYMBOL_MEQ = 33,                       /* MEQ  */
  YYSYMBOL_ASSIGN = 34,                    /* ASSIGN  */
  YYSYMBOL_PLUS = 35,                      /* PLUS  */
  YYSYMBOL_MINUS = 36,                     /* MINUS  */
  YYSYMBOL_MULT = 37,                      /* MULT  */
  YYSYMBOL_DIV = 38,                       /* DIV  */
  YYSYMBOL_MOD = 39,                       /* MOD  */
  YYSYMBOL_AND = 40,                       /* AND  */
  YYSYMBOL_OR = 41,                        /* OR  */
  YYSYMBOL_NOT = 42,                       /* NOT  */
  YYSYMBOL_INC = 43,                       /* INC  */
  YYSYMBOL_DEC = 44,                       /* DEC  */
  YYSYMBOL_SEMICOLON = 45,                 /* SEMICOLON  */
  YYSYMBOL_COMMA = 46,                     /* COMMA  */
  YYSYMBOL_LPAREN = 47,                    /* LPAREN  */
  YYSYMBOL_RPAREN = 48,                    /* RPAREN  */
  YYSYMBOL_LBRACE = 49,                    /* LBRACE  */
  YYSYMBOL_RBRACE = 50,                    /* RBRACE  */
  YYSYMBOL_LBRACKET = 51,                  /* LBRACKET  */
  YYSYMBOL_RBRACKET = 52,                  /* RBRACKET  */
  YYSYMBOL_AMPERSAND = 53,                 /* AMPERSAND  */
  YYSYMBOL_YYACCEPT = 54,                  /* $accept  */
  YYSYMBOL_programa = 55,                  /* programa  */
  YYSYMBOL_main_func = 56,                 /* main_func  */
  YYSYMBOL_funciones = 57,                 /* funciones  */
  YYSYMBOL_funcion = 58,                   /* funcion  */
  YYSYMBOL_parametro_list = 59,            /* parametro_list  */
  YYSYMBOL_parametro = 60,                 /* parametro  */
  YYSYMBOL_arg_list = 61,                  /* arg_list  */
  YYSYMBOL_stmts = 62,                     /* stmts  */
  YYSYMBOL_stmt = 63,                      /* stmt  */
  YYSYMBOL_init_list = 64,                 /* init_list  */
  YYSYMBOL_var_list = 65,                  /* var_list  */
  YYSYMBOL_expression_list = 66,           /* expression_list  */
  YYSYMBOL_lista_ids = 67,                 /* lista_ids  */
  YYSYMBOL_else_stmt = 68,                 /* else_stmt  */
  YYSYMBOL_for_init = 69,                  /* for_init  */
  YYSYMBOL_for_update = 70,                /* for_update  */
  YYSYMBOL_expression = 71,                /* expression  */
  YYSYMBOL_logic = 72,                     /* logic  */
  YYSYMBOL_rel = 73,                       /* rel  */
  YYSYMBOL_add = 74,                       /* add  */
  YYSYMBOL_mult = 75,                      /* mult  */
  YYSYMBOL_unary = 76,                     /* unary  */
  YYSYMBOL_factor = 77,                    /* factor  */
  YYSYMBOL_tipo = 78                       /* tipo  */
};
typedef enum yysymbol_kind_t yysymbol_kind_t;




#ifdef short
# undef short
#endif

/* On compilers that do not define __PTRDIFF_MAX__ etc., make sure
   <limits.h> and (if available) <stdint.h> are included
   so that the code can choose integer types of a good width.  */

#ifndef __PTRDIFF_MAX__
# include <limits.h> /* INFRINGES ON USER NAME SPACE */
# if defined __STDC_VERSION__ && 199901 <= __STDC_VERSION__
#  include <stdint.h> /* INFRINGES ON USER NAME SPACE */
#  define YY_STDINT_H
# endif
#endif

/* Narrow types that promote to a signed type and that can represent a
   signed or unsigned integer of at least N bits.  In tables they can
   save space and decrease cache pressure.  Promoting to a signed type
   helps avoid bugs in integer arithmetic.  */

#ifdef __INT_LEAST8_MAX__
typedef __INT_LEAST8_TYPE__ yytype_int8;
#elif defined YY_STDINT_H
typedef int_least8_t yytype_int8;
#else
typedef signed char yytype_int8;
#endif

#ifdef __INT_LEAST16_MAX__
typedef __INT_LEAST16_TYPE__ yytype_int16;
#elif defined YY_STDINT_H
typedef int_least16_t yytype_int16;
#else
typedef short yytype_int16;
#endif

/* Work around bug in HP-UX 11.23, which defines these macros
   incorrectly for preprocessor constants.  This workaround can likely
   be removed in 2023, as HPE has promised support for HP-UX 11.23
   (aka HP-UX 11i v2) only through the end of 2022; see Table 2 of
   <https://h20195.www2.hpe.com/V2/getpdf.aspx/4AA4-7673ENW.pdf>.  */
#ifdef __hpux
# undef UINT_LEAST8_MAX
# undef UINT_LEAST16_MAX
# define UINT_LEAST8_MAX 255
# define UINT_LEAST16_MAX 65535
#endif

#if defined __UINT_LEAST8_MAX__ && __UINT_LEAST8_MAX__ <= __INT_MAX__
typedef __UINT_LEAST8_TYPE__ yytype_uint8;
#elif (!defined __UINT_LEAST8_MAX__ && defined YY_STDINT_H \
       && UINT_LEAST8_MAX <= INT_MAX)
typedef uint_least8_t yytype_uint8;
#elif !defined __UINT_LEAST8_MAX__ && UCHAR_MAX <= INT_MAX
typedef unsigned char yytype_uint8;
#else
typedef short yytype_uint8;
#endif

#if defined __UINT_LEAST16_MAX__ && __UINT_LEAST16_MAX__ <= __INT_MAX__
typedef __UINT_LEAST16_TYPE__ yytype_uint16;
#elif (!defined __UINT_LEAST16_MAX__ && defined YY_STDINT_H \
       && UINT_LEAST16_MAX <= INT_MAX)
typedef uint_least16_t yytype_uint16;
#elif !defined __UINT_LEAST16_MAX__ && USHRT_MAX <= INT_MAX
typedef unsigned short yytype_uint16;
#else
typedef int yytype_uint16;
#endif

#ifndef YYPTRDIFF_T
# if defined __PTRDIFF_TYPE__ && defined __PTRDIFF_MAX__
#  define YYPTRDIFF_T __PTRDIFF_TYPE__
#  define YYPTRDIFF_MAXIMUM __PTRDIFF_MAX__
# elif defined PTRDIFF_MAX
#  ifndef ptrdiff_t
#   include <stddef.h> /* INFRINGES ON USER NAME SPACE */
#  endif
#  define YYPTRDIFF_T ptrdiff_t
#  define YYPTRDIFF_MAXIMUM PTRDIFF_MAX
# else
#  define YYPTRDIFF_T long
#  define YYPTRDIFF_MAXIMUM LONG_MAX
# endif
#endif

#ifndef YYSIZE_T
# ifdef __SIZE_TYPE__
#  define YYSIZE_T __SIZE_TYPE__
# elif defined size_t
#  define YYSIZE_T size_t
# elif defined __STDC_VERSION__ && 199901 <= __STDC_VERSION__
#  include <stddef.h> /* INFRINGES ON USER NAME SPACE */
#  define YYSIZE_T size_t
# else
#  define YYSIZE_T unsigned
# endif
#endif

#define YYSIZE_MAXIMUM                                  \
  YY_CAST (YYPTRDIFF_T,                                 \
           (YYPTRDIFF_MAXIMUM < YY_CAST (YYSIZE_T, -1)  \
            ? YYPTRDIFF_MAXIMUM                         \
            : YY_CAST (YYSIZE_T, -1)))

#define YYSIZEOF(X) YY_CAST (YYPTRDIFF_T, sizeof (X))


/* Stored state numbers (used for stacks). */
typedef yytype_uint8 yy_state_t;

/* State numbers in computations.  */
typedef int yy_state_fast_t;

#ifndef YY_
# if defined YYENABLE_NLS && YYENABLE_NLS
#  if ENABLE_NLS
#   include <libintl.h> /* INFRINGES ON USER NAME SPACE */
#   define YY_(Msgid) dgettext ("bison-runtime", Msgid)
#  endif
# endif
# ifndef YY_
#  define YY_(Msgid) Msgid
# endif
#endif


#ifndef YY_ATTRIBUTE_PURE
# if defined __GNUC__ && 2 < __GNUC__ + (96 <= __GNUC_MINOR__)
#  define YY_ATTRIBUTE_PURE __attribute__ ((__pure__))
# else
#  define YY_ATTRIBUTE_PURE
# endif
#endif

#ifndef YY_ATTRIBUTE_UNUSED
# if defined __GNUC__ && 2 < __GNUC__ + (7 <= __GNUC_MINOR__)
#  define YY_ATTRIBUTE_UNUSED __attribute__ ((__unused__))
# else
#  define YY_ATTRIBUTE_UNUSED
# endif
#endif

/* Suppress unused-variable warnings by "using" E.  */
#if ! defined lint || defined __GNUC__
# define YY_USE(E) ((void) (E))
#else
# define YY_USE(E) /* empty */
#endif

/* Suppress an incorrect diagnostic about yylval being uninitialized.  */
#if defined __GNUC__ && ! defined __ICC && 406 <= __GNUC__ * 100 + __GNUC_MINOR__
# if __GNUC__ * 100 + __GNUC_MINOR__ < 407
#  define YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN                           \
    _Pragma ("GCC diagnostic push")                                     \
    _Pragma ("GCC diagnostic ignored \"-Wuninitialized\"")
# else
#  define YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN                           \
    _Pragma ("GCC diagnostic push")                                     \
    _Pragma ("GCC diagnostic ignored \"-Wuninitialized\"")              \
    _Pragma ("GCC diagnostic ignored \"-Wmaybe-uninitialized\"")
# endif
# define YY_IGNORE_MAYBE_UNINITIALIZED_END      \
    _Pragma ("GCC diagnostic pop")
#else
# define YY_INITIAL_VALUE(Value) Value
#endif
#ifndef YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN
# define YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN
# define YY_IGNORE_MAYBE_UNINITIALIZED_END
#endif
#ifndef YY_INITIAL_VALUE
# define YY_INITIAL_VALUE(Value) /* Nothing. */
#endif

#if defined __cplusplus && defined __GNUC__ && ! defined __ICC && 6 <= __GNUC__
# define YY_IGNORE_USELESS_CAST_BEGIN                          \
    _Pragma ("GCC diagnostic push")                            \
    _Pragma ("GCC diagnostic ignored \"-Wuseless-cast\"")
# define YY_IGNORE_USELESS_CAST_END            \
    _Pragma ("GCC diagnostic pop")
#endif
#ifndef YY_IGNORE_USELESS_CAST_BEGIN
# define YY_IGNORE_USELESS_CAST_BEGIN
# define YY_IGNORE_USELESS_CAST_END
#endif


#define YY_ASSERT(E) ((void) (0 && (E)))

#if !defined yyoverflow

/* The parser invokes alloca or malloc; define the necessary symbols.  */

# ifdef YYSTACK_USE_ALLOCA
#  if YYSTACK_USE_ALLOCA
#   ifdef __GNUC__
#    define YYSTACK_ALLOC __builtin_alloca
#   elif defined __BUILTIN_VA_ARG_INCR
#    include <alloca.h> /* INFRINGES ON USER NAME SPACE */
#   elif defined _AIX
#    define YYSTACK_ALLOC __alloca
#   elif defined _MSC_VER
#    include <malloc.h> /* INFRINGES ON USER NAME SPACE */
#    define alloca _alloca
#   else
#    define YYSTACK_ALLOC alloca
#    if ! defined _ALLOCA_H && ! defined EXIT_SUCCESS
#     include <stdlib.h> /* INFRINGES ON USER NAME SPACE */
      /* Use EXIT_SUCCESS as a witness for stdlib.h.  */
#     ifndef EXIT_SUCCESS
#      define EXIT_SUCCESS 0
#     endif
#    endif
#   endif
#  endif
# endif

# ifdef YYSTACK_ALLOC
   /* Pacify GCC's 'empty if-body' warning.  */
#  define YYSTACK_FREE(Ptr) do { /* empty */; } while (0)
#  ifndef YYSTACK_ALLOC_MAXIMUM
    /* The OS might guarantee only one guard page at the bottom of the stack,
       and a page size can be as small as 4096 bytes.  So we cannot safely
       invoke alloca (N) if N exceeds 4096.  Use a slightly smaller number
       to allow for a few compiler-allocated temporary stack slots.  */
#   define YYSTACK_ALLOC_MAXIMUM 4032 /* reasonable circa 2006 */
#  endif
# else
#  define YYSTACK_ALLOC YYMALLOC
#  define YYSTACK_FREE YYFREE
#  ifndef YYSTACK_ALLOC_MAXIMUM
#   define YYSTACK_ALLOC_MAXIMUM YYSIZE_MAXIMUM
#  endif
#  if (defined __cplusplus && ! defined EXIT_SUCCESS \
       && ! ((defined YYMALLOC || defined malloc) \
             && (defined YYFREE || defined free)))
#   include <stdlib.h> /* INFRINGES ON USER NAME SPACE */
#   ifndef EXIT_SUCCESS
#    define EXIT_SUCCESS 0
#   endif
#  endif
#  ifndef YYMALLOC
#   define YYMALLOC malloc
#   if ! defined malloc && ! defined EXIT_SUCCESS
void *malloc (YYSIZE_T); /* INFRINGES ON USER NAME SPACE */
#   endif
#  endif
#  ifndef YYFREE
#   define YYFREE free
#   if ! defined free && ! defined EXIT_SUCCESS
void free (void *); /* INFRINGES ON USER NAME SPACE */
#   endif
#  endif
# endif
#endif /* !defined yyoverflow */

#if (! defined yyoverflow \
     && (! defined __cplusplus \
         || (defined YYSTYPE_IS_TRIVIAL && YYSTYPE_IS_TRIVIAL)))

/* A type that is properly aligned for any stack member.  */
union yyalloc
{
  yy_state_t yyss_alloc;
  YYSTYPE yyvs_alloc;
};

/* The size of the maximum gap between one aligned stack and the next.  */
# define YYSTACK_GAP_MAXIMUM (YYSIZEOF (union yyalloc) - 1)

/* The size of an array large to enough to hold all stacks, each with
   N elements.  */
# define YYSTACK_BYTES(N) \
     ((N) * (YYSIZEOF (yy_state_t) + YYSIZEOF (YYSTYPE)) \
      + YYSTACK_GAP_MAXIMUM)

# define YYCOPY_NEEDED 1

/* Relocate STACK from its old location to the new one.  The
   local variables YYSIZE and YYSTACKSIZE give the old and new number of
   elements in the stack, and YYPTR gives the new location of the
   stack.  Advance YYPTR to a properly aligned location for the next
   stack.  */
# define YYSTACK_RELOCATE(Stack_alloc, Stack)                           \
    do                                                                  \
      {                                                                 \
        YYPTRDIFF_T yynewbytes;                                         \
        YYCOPY (&yyptr->Stack_alloc, Stack, yysize);                    \
        Stack = &yyptr->Stack_alloc;                                    \
        yynewbytes = yystacksize * YYSIZEOF (*Stack) + YYSTACK_GAP_MAXIMUM; \
        yyptr += yynewbytes / YYSIZEOF (*yyptr);                        \
      }                                                                 \
    while (0)

#endif

#if defined YYCOPY_NEEDED && YYCOPY_NEEDED
/* Copy COUNT objects from SRC to DST.  The source and destination do
   not overlap.  */
# ifndef YYCOPY
#  if defined __GNUC__ && 1 < __GNUC__
#   define YYCOPY(Dst, Src, Count) \
      __builtin_memcpy (Dst, Src, YY_CAST (YYSIZE_T, (Count)) * sizeof (*(Src)))
#  else
#   define YYCOPY(Dst, Src, Count)              \
      do                                        \
        {                                       \
          YYPTRDIFF_T yyi;                      \
          for (yyi = 0; yyi < (Count); yyi++)   \
            (Dst)[yyi] = (Src)[yyi];            \
        }                                       \
      while (0)
#  endif
# endif
#endif /* !YYCOPY_NEEDED */

/* YYFINAL -- State number of the termination state.  */
#define YYFINAL  3
/* YYLAST -- Last index in YYTABLE.  */
#define YYLAST   627

/* YYNTOKENS -- Number of terminals.  */
#define YYNTOKENS  54
/* YYNNTS -- Number of nonterminals.  */
#define YYNNTS  25
/* YYNRULES -- Number of rules.  */
#define YYNRULES  96
/* YYNSTATES -- Number of states.  */
#define YYNSTATES  235

/* YYMAXUTOK -- Last valid token kind.  */
#define YYMAXUTOK   308


/* YYTRANSLATE(TOKEN-NUM) -- Symbol number corresponding to TOKEN-NUM
   as returned by yylex, with out-of-bounds checking.  */
#define YYTRANSLATE(YYX)                                \
  (0 <= (YYX) && (YYX) <= YYMAXUTOK                     \
   ? YY_CAST (yysymbol_kind_t, yytranslate[YYX])        \
   : YYSYMBOL_YYUNDEF)

/* YYTRANSLATE[TOKEN-NUM] -- Symbol number corresponding to TOKEN-NUM
   as returned by yylex.  */
static const yytype_int8 yytranslate[] =
{
       0,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     2,     2,     2,     2,
       2,     2,     2,     2,     2,     2,     1,     2,     3,     4,
       5,     6,     7,     8,     9,    10,    11,    12,    13,    14,
      15,    16,    17,    18,    19,    20,    21,    22,    23,    24,
      25,    26,    27,    28,    29,    30,    31,    32,    33,    34,
      35,    36,    37,    38,    39,    40,    41,    42,    43,    44,
      45,    46,    47,    48,    49,    50,    51,    52,    53
};

#if YYDEBUG
/* YYRLINE[YYN] -- Source line where rule number YYN was defined.  */
static const yytype_int16 yyrline[] =
{
       0,   175,   175,   183,   193,   206,   207,   211,   221,   234,
     235,   236,   246,   252,   258,   267,   268,   269,   279,   280,
     284,   292,   301,   309,   317,   325,   333,   341,   349,   357,
     368,   379,   391,   403,   411,   419,   420,   428,   436,   444,
     452,   461,   469,   479,   480,   484,   492,   500,   511,   512,
     516,   517,   521,   522,   536,   537,   538,   542,   543,   544,
     545,   549,   550,   554,   555,   559,   560,   561,   562,   563,
     564,   565,   569,   570,   571,   575,   576,   577,   578,   582,
     583,   584,   585,   589,   590,   591,   592,   593,   594,   595,
     599,   600,   601,   602,   603,   604,   605
};
#endif

/** Accessing symbol of state STATE.  */
#define YY_ACCESSING_SYMBOL(State) YY_CAST (yysymbol_kind_t, yystos[State])

#if YYDEBUG || 0
/* The user-facing name of the symbol whose (internal) number is
   YYSYMBOL.  No bounds checking.  */
static const char *yysymbol_name (yysymbol_kind_t yysymbol) YY_ATTRIBUTE_UNUSED;

/* YYTNAME[SYMBOL-NUM] -- String name of the symbol SYMBOL-NUM.
   First, the terminals, then, starting at YYNTOKENS, nonterminals.  */
static const char *const yytname[] =
{
  "\"end of file\"", "error", "\"invalid token\"", "ID", "NUM", "STRING",
  "CARACTER", "MAIN_ID", "FORMAT_SPEC", "INT", "FLOAT", "CHAR", "VOID",
  "DOUBLE", "BOOL", "STRING_TYPE", "IF", "ELSE", "WHILE", "FOR", "DO",
  "BREAK", "PRINTF", "SCANF", "RETURN", "CONTINUE", "EQ", "NEQ", "LEQ",
  "GEQ", "LT", "GT", "MQ", "MEQ", "ASSIGN", "PLUS", "MINUS", "MULT", "DIV",
  "MOD", "AND", "OR", "NOT", "INC", "DEC", "SEMICOLON", "COMMA", "LPAREN",
  "RPAREN", "LBRACE", "RBRACE", "LBRACKET", "RBRACKET", "AMPERSAND",
  "$accept", "programa", "main_func", "funciones", "funcion",
  "parametro_list", "parametro", "arg_list", "stmts", "stmt", "init_list",
  "var_list", "expression_list", "lista_ids", "else_stmt", "for_init",
  "for_update", "expression", "logic", "rel", "add", "mult", "unary",
  "factor", "tipo", YY_NULLPTR
};

static const char *
yysymbol_name (yysymbol_kind_t yysymbol)
{
  return yytname[yysymbol];
}
#endif

#define YYPACT_NINF (-67)

#define yypact_value_is_default(Yyn) \
  ((Yyn) == YYPACT_NINF)

#define YYTABLE_NINF (-1)

#define yytable_value_is_error(Yyn) \
  0

/* YYPACT[STATE-NUM] -- Index in YYTABLE of the portion describing
   STATE-NUM.  */
static const yytype_int16 yypact[] =
{
     -67,     8,    61,   -67,    -2,   -67,   -67,    25,   -67,   -67,
     -67,   -67,   -67,    -1,   -33,    14,    30,    48,   271,   271,
     271,   271,   -67,   -67,   -15,   -67,    50,    75,   109,   138,
     271,    60,    65,    98,   107,   132,   -67,   -67,    13,   -67,
     -67,   -67,    78,   -10,   -67,   -67,   -67,   126,   179,   185,
     126,   -67,   -37,    84,   -67,   197,   113,   -67,   -67,   193,
     241,   289,   187,   153,   154,   163,   173,   184,   192,   194,
     101,   191,   -67,   -67,   -67,   214,   246,   126,   126,   -67,
     -67,   -67,   -12,   126,   -67,   126,   126,   126,   126,   126,
     126,   126,   126,   126,   126,   126,   126,   -67,   -67,   -67,
     126,   126,   126,   213,   224,   126,   126,   126,   264,   -67,
     -67,   126,   136,   -67,    21,   230,   -67,   337,   126,   -21,
      40,   121,   139,   230,   -14,   -67,    84,   -67,   140,   140,
     140,   140,   140,   140,   113,   113,   -67,   -67,   -67,    67,
      69,    74,   -67,   -67,   146,     6,    10,   238,   242,   286,
     385,   189,   250,   222,   -67,   126,   -67,    77,   126,   293,
     -67,   303,   -67,   318,   126,   -67,   -67,   -67,   -67,   -67,
     277,   274,   275,   126,   126,   291,   308,   282,   276,   283,
     230,   -67,    92,   278,   -67,   -67,   230,   -67,   -67,   -67,
     230,    93,   126,   284,   -67,   329,   -67,   -67,   299,   433,
     481,   331,   230,   126,   287,   288,   327,   -67,     0,   297,
      11,   309,   126,   314,   -67,   126,   -67,   -67,   315,   320,
     -67,   103,   230,   -67,   230,   -67,   -67,   126,   321,   529,
     577,   230,   -67,   -67,   -67
};

/* YYDEFACT[STATE-NUM] -- Default reduction number in state STATE-NUM.
   Performed when YYTABLE does not specify something else to do.  Zero
   means the default is an error.  */
static const yytype_int8 yydefact[] =
{
       5,     0,     0,     1,    90,    91,    92,    93,    94,    95,
      96,     2,     6,     0,     0,     0,     0,     0,     9,     9,
       9,     9,    90,    93,     0,    10,     0,     0,     0,     0,
       0,     0,    12,     0,     0,     0,    11,    18,     0,    18,
      18,    18,     0,    84,    83,    85,    86,     0,     0,     0,
       0,    13,     0,    61,    63,    65,    72,    75,    79,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,    18,     4,    19,     0,     0,    15,     0,    80,
      81,    82,     0,     0,    14,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     8,     7,     3,
       0,     0,     0,     0,     0,    15,     0,     0,    56,    18,
      33,    15,    15,    28,     0,    48,    34,     0,     0,    45,
       0,     0,     0,    16,     0,    88,    62,    64,    66,    67,
      70,    71,    68,    69,    73,    74,    76,    77,    78,     0,
       0,     0,    36,    37,     0,     0,     0,     0,     0,     0,
       0,     0,    85,     0,    27,     0,    35,     0,     0,     0,
      39,     0,    22,     0,     0,    87,    89,    41,    42,    23,
      87,     0,     0,     0,     0,     0,     0,     0,     0,     0,
      49,    38,     0,     0,    47,    51,    17,    20,    18,    18,
      55,     0,     0,     0,    24,     0,    26,    21,    46,     0,
       0,    60,    54,     0,     0,     0,    52,    30,     0,     0,
       0,     0,     0,     0,    29,     0,    57,    58,     0,     0,
      25,     0,    43,    18,    59,    18,    32,     0,     0,     0,
       0,    44,    40,    53,    31
};

/* YYPGOTO[NTERM-NUM].  */
static const yytype_int16 yypgoto[] =
{
     -67,   -67,   -67,   -67,   -67,   143,   338,   -66,   -30,   -67,
     -67,   -67,   -67,   -67,   -67,   -67,   -67,   -38,   290,   285,
     229,    79,   -46,   -39,     5
};

/* YYDEFGOTO[NTERM-NUM].  */
static const yytype_uint8 yydefgoto[] =
{
       0,     1,    11,     2,    12,    24,    25,   122,    42,    74,
     221,   120,   114,   121,   214,   148,   209,   123,    53,    54,
      55,    56,    57,    58,    76
};

/* YYTABLE[YYPACT[STATE-NUM]] -- What to do in state STATE-NUM.  If
   positive, shift that token.  If negative, reduce the rule whose
   number is the opposite.  If YYTABLE_NINF, syntax error.  */
static const yytype_uint8 yytable[] =
{
      52,    79,    16,    75,    83,    14,    17,    13,     3,    59,
      60,    61,    82,   158,    18,    84,    43,    44,    45,    46,
      75,    75,    75,    26,    26,    26,    26,    83,    15,    83,
     159,    30,   115,    31,   215,    26,   125,    77,   166,   144,
     124,    78,   117,   216,   217,   151,   153,    83,   136,   137,
     138,    83,    83,    32,   171,    47,    48,    49,   172,   219,
      50,    19,   139,   140,   141,    51,   154,   155,   145,   146,
       4,     5,     6,     7,     8,     9,    10,    20,    75,   150,
     157,    62,    44,    45,    46,   160,   161,    22,     5,     6,
      23,     8,     9,    10,    63,    21,    64,    65,    66,    67,
      68,    69,    70,    71,    43,    44,    45,    46,    83,    37,
      83,    75,   167,   149,   168,    83,    38,   180,    83,   169,
     182,    30,   181,    33,    85,    50,   186,    72,    73,    43,
      44,    45,    46,    83,    83,   190,   191,   197,   201,    43,
      44,   152,    46,    47,    48,    49,   113,    39,    50,   227,
      94,    95,    96,   228,   202,    30,    40,    34,   199,   200,
      75,    75,    27,    28,    29,   210,   162,   163,    47,    48,
      49,   134,   135,    50,   222,    92,    93,   224,    47,    48,
      49,    41,    80,    50,    30,   164,    35,   165,    81,   231,
      75,    75,   164,   229,   170,   230,    62,    44,    45,    46,
     106,   107,    22,     5,     6,    23,     8,     9,    10,    63,
     108,    64,    65,    66,    67,    68,    69,    70,    71,   100,
     101,   102,   109,    86,    87,    88,    89,    90,    91,   110,
     103,   104,    92,    93,   105,   164,   116,   177,    78,   111,
      50,   112,    72,    97,    62,    44,    45,    46,   118,   119,
      22,     5,     6,    23,     8,     9,    10,    63,   142,    64,
      65,    66,    67,    68,    69,    70,    71,   147,   164,   143,
     179,    83,   173,    22,     5,     6,    23,     8,     9,    10,
      22,     5,     6,    23,     8,     9,    10,   174,    50,   175,
      72,    98,    62,    44,    45,    46,   178,   183,    22,     5,
       6,    23,     8,     9,    10,    63,   184,    64,    65,    66,
      67,    68,    69,    70,    71,   128,   129,   130,   131,   132,
     133,   185,   187,   188,   189,   192,   193,   194,   196,   195,
     198,   203,   204,   205,   208,   211,    50,   212,    72,    99,
      62,    44,    45,    46,   213,   218,    22,     5,     6,    23,
       8,     9,    10,    63,   220,    64,    65,    66,    67,    68,
      69,    70,    71,   223,   225,   226,   232,     0,    36,     0,
     127,     0,     0,   126,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,    50,     0,    72,   156,    62,    44,
      45,    46,     0,     0,    22,     5,     6,    23,     8,     9,
      10,    63,     0,    64,    65,    66,    67,    68,    69,    70,
      71,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,    50,     0,    72,   176,    62,    44,    45,    46,
       0,     0,    22,     5,     6,    23,     8,     9,    10,    63,
       0,    64,    65,    66,    67,    68,    69,    70,    71,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
      50,     0,    72,   206,    62,    44,    45,    46,     0,     0,
      22,     5,     6,    23,     8,     9,    10,    63,     0,    64,
      65,    66,    67,    68,    69,    70,    71,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,    50,     0,
      72,   207,    62,    44,    45,    46,     0,     0,    22,     5,
       6,    23,     8,     9,    10,    63,     0,    64,    65,    66,
      67,    68,    69,    70,    71,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,    50,     0,    72,   233,
      62,    44,    45,    46,     0,     0,    22,     5,     6,    23,
       8,     9,    10,    63,     0,    64,    65,    66,    67,    68,
      69,    70,    71,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,     0,     0,     0,     0,     0,     0,
       0,     0,     0,     0,    50,     0,    72,   234
};

static const yytype_int16 yycheck[] =
{
      38,    47,     3,    42,    41,     7,     7,     2,     0,    39,
      40,    41,    50,    34,    47,    52,     3,     4,     5,     6,
      59,    60,    61,    18,    19,    20,    21,    41,     3,    41,
      51,    46,    70,    48,    34,    30,    48,    47,    52,   105,
      78,    51,    72,    43,    44,   111,   112,    41,    94,    95,
      96,    41,    41,     3,    48,    42,    43,    44,    48,    48,
      47,    47,   100,   101,   102,    52,    45,    46,   106,   107,
       9,    10,    11,    12,    13,    14,    15,    47,   117,   109,
     118,     3,     4,     5,     6,    45,    46,     9,    10,    11,
      12,    13,    14,    15,    16,    47,    18,    19,    20,    21,
      22,    23,    24,    25,     3,     4,     5,     6,    41,    49,
      41,   150,    45,   108,    45,    41,    51,   155,    41,    45,
     158,    46,    45,    48,    40,    47,   164,    49,    50,     3,
       4,     5,     6,    41,    41,   173,   174,    45,    45,     3,
       4,     5,     6,    42,    43,    44,    45,    49,    47,    46,
      37,    38,    39,    50,   192,    46,    49,    48,   188,   189,
     199,   200,    19,    20,    21,   203,    45,    46,    42,    43,
      44,    92,    93,    47,   212,    35,    36,   215,    42,    43,
      44,    49,     3,    47,    46,    46,    48,    48,     3,   227,
     229,   230,    46,   223,    48,   225,     3,     4,     5,     6,
      47,    47,     9,    10,    11,    12,    13,    14,    15,    16,
      47,    18,    19,    20,    21,    22,    23,    24,    25,    32,
      33,    34,    49,    26,    27,    28,    29,    30,    31,    45,
      43,    44,    35,    36,    47,    46,    45,    48,    51,    47,
      47,    47,    49,    50,     3,     4,     5,     6,    34,     3,
       9,    10,    11,    12,    13,    14,    15,    16,    45,    18,
      19,    20,    21,    22,    23,    24,    25,     3,    46,    45,
      48,    41,    34,     9,    10,    11,    12,    13,    14,    15,
       9,    10,    11,    12,    13,    14,    15,    45,    47,     3,
      49,    50,     3,     4,     5,     6,    46,     4,     9,    10,
      11,    12,    13,    14,    15,    16,     3,    18,    19,    20,
      21,    22,    23,    24,    25,    86,    87,    88,    89,    90,
      91,     3,    45,    49,    49,    34,    18,    45,    45,    53,
      52,    47,     3,    34,     3,    48,    47,    49,    49,    50,
       3,     4,     5,     6,    17,    48,     9,    10,    11,    12,
      13,    14,    15,    16,    45,    18,    19,    20,    21,    22,
      23,    24,    25,    49,    49,    45,    45,    -1,    30,    -1,
      85,    -1,    -1,    83,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    47,    -1,    49,    50,     3,     4,
       5,     6,    -1,    -1,     9,    10,    11,    12,    13,    14,
      15,    16,    -1,    18,    19,    20,    21,    22,    23,    24,
      25,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    47,    -1,    49,    50,     3,     4,     5,     6,
      -1,    -1,     9,    10,    11,    12,    13,    14,    15,    16,
      -1,    18,    19,    20,    21,    22,    23,    24,    25,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      47,    -1,    49,    50,     3,     4,     5,     6,    -1,    -1,
       9,    10,    11,    12,    13,    14,    15,    16,    -1,    18,
      19,    20,    21,    22,    23,    24,    25,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    47,    -1,
      49,    50,     3,     4,     5,     6,    -1,    -1,     9,    10,
      11,    12,    13,    14,    15,    16,    -1,    18,    19,    20,
      21,    22,    23,    24,    25,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    47,    -1,    49,    50,
       3,     4,     5,     6,    -1,    -1,     9,    10,    11,    12,
      13,    14,    15,    16,    -1,    18,    19,    20,    21,    22,
      23,    24,    25,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,    -1,
      -1,    -1,    -1,    -1,    47,    -1,    49,    50
};

/* YYSTOS[STATE-NUM] -- The symbol kind of the accessing symbol of
   state STATE-NUM.  */
static const yytype_int8 yystos[] =
{
       0,    55,    57,     0,     9,    10,    11,    12,    13,    14,
      15,    56,    58,    78,     7,     3,     3,     7,    47,    47,
      47,    47,     9,    12,    59,    60,    78,    59,    59,    59,
      46,    48,     3,    48,    48,    48,    60,    49,    51,    49,
      49,    49,    62,     3,     4,     5,     6,    42,    43,    44,
      47,    52,    71,    72,    73,    74,    75,    76,    77,    62,
      62,    62,     3,    16,    18,    19,    20,    21,    22,    23,
      24,    25,    49,    50,    63,    77,    78,    47,    51,    76,
       3,     3,    71,    41,    52,    40,    26,    27,    28,    29,
      30,    31,    35,    36,    37,    38,    39,    50,    50,    50,
      32,    33,    34,    43,    44,    47,    47,    47,    47,    49,
      45,    47,    47,    45,    66,    71,    45,    62,    34,     3,
      65,    67,    61,    71,    71,    48,    72,    73,    74,    74,
      74,    74,    74,    74,    75,    75,    76,    76,    76,    71,
      71,    71,    45,    45,    61,    71,    71,     3,    69,    78,
      62,    61,     5,    61,    45,    46,    50,    71,    34,    51,
      45,    46,    45,    46,    46,    48,    52,    45,    45,    45,
      48,    48,    48,    34,    45,     3,    50,    48,    46,    48,
      71,    45,    71,     4,     3,     3,    71,    45,    49,    49,
      71,    71,    34,    18,    45,    53,    45,    45,    52,    62,
      62,    45,    71,    47,     3,    34,    50,    50,     3,    70,
      71,    48,    49,    17,    68,    34,    43,    44,    48,    48,
      45,    64,    71,    49,    71,    49,    45,    46,    50,    62,
      62,    71,    45,    50,    50
};

/* YYR1[RULE-NUM] -- Symbol kind of the left-hand side of rule RULE-NUM.  */
static const yytype_int8 yyr1[] =
{
       0,    54,    55,    56,    56,    57,    57,    58,    58,    59,
      59,    59,    60,    60,    60,    61,    61,    61,    62,    62,
      63,    63,    63,    63,    63,    63,    63,    63,    63,    63,
      63,    63,    63,    63,    63,    63,    63,    63,    63,    63,
      63,    63,    63,    64,    64,    65,    65,    65,    66,    66,
      67,    67,    68,    68,    69,    69,    69,    70,    70,    70,
      70,    71,    71,    72,    72,    73,    73,    73,    73,    73,
      73,    73,    74,    74,    74,    75,    75,    75,    75,    76,
      76,    76,    76,    77,    77,    77,    77,    77,    77,    77,
      78,    78,    78,    78,    78,    78,    78
};

/* YYR2[RULE-NUM] -- Number of symbols on the right-hand side of rule RULE-NUM.  */
static const yytype_int8 yyr2[] =
{
       0,     2,     2,     8,     8,     0,     2,     8,     8,     0,
       1,     3,     2,     4,     5,     0,     1,     3,     0,     2,
       5,     5,     3,     4,     5,     8,     5,     3,     2,     8,
       7,    11,     9,     2,     2,     3,     3,     3,     4,     3,
      10,     4,     4,     1,     3,     1,     4,     3,     1,     3,
       1,     3,     0,     4,     4,     3,     0,     2,     2,     3,
       0,     1,     3,     1,     3,     1,     3,     3,     3,     3,
       3,     3,     1,     3,     3,     1,     3,     3,     3,     1,
       2,     2,     2,     1,     1,     1,     1,     4,     3,     4,
       1,     1,     1,     1,     1,     1,     1
};


enum { YYENOMEM = -2 };

#define yyerrok         (yyerrstatus = 0)
#define yyclearin       (yychar = YYEMPTY)

#define YYACCEPT        goto yyacceptlab
#define YYABORT         goto yyabortlab
#define YYERROR         goto yyerrorlab
#define YYNOMEM         goto yyexhaustedlab


#define YYRECOVERING()  (!!yyerrstatus)

#define YYBACKUP(Token, Value)                                    \
  do                                                              \
    if (yychar == YYEMPTY)                                        \
      {                                                           \
        yychar = (Token);                                         \
        yylval = (Value);                                         \
        YYPOPSTACK (yylen);                                       \
        yystate = *yyssp;                                         \
        goto yybackup;                                            \
      }                                                           \
    else                                                          \
      {                                                           \
        yyerror (YY_("syntax error: cannot back up")); \
        YYERROR;                                                  \
      }                                                           \
  while (0)

/* Backward compatibility with an undocumented macro.
   Use YYerror or YYUNDEF. */
#define YYERRCODE YYUNDEF


/* Enable debugging if requested.  */
#if YYDEBUG

# ifndef YYFPRINTF
#  include <stdio.h> /* INFRINGES ON USER NAME SPACE */
#  define YYFPRINTF fprintf
# endif

# define YYDPRINTF(Args)                        \
do {                                            \
  if (yydebug)                                  \
    YYFPRINTF Args;                             \
} while (0)




# define YY_SYMBOL_PRINT(Title, Kind, Value, Location)                    \
do {                                                                      \
  if (yydebug)                                                            \
    {                                                                     \
      YYFPRINTF (stderr, "%s ", Title);                                   \
      yy_symbol_print (stderr,                                            \
                  Kind, Value); \
      YYFPRINTF (stderr, "\n");                                           \
    }                                                                     \
} while (0)


/*-----------------------------------.
| Print this symbol's value on YYO.  |
`-----------------------------------*/

static void
yy_symbol_value_print (FILE *yyo,
                       yysymbol_kind_t yykind, YYSTYPE const * const yyvaluep)
{
  FILE *yyoutput = yyo;
  YY_USE (yyoutput);
  if (!yyvaluep)
    return;
  YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN
  YY_USE (yykind);
  YY_IGNORE_MAYBE_UNINITIALIZED_END
}


/*---------------------------.
| Print this symbol on YYO.  |
`---------------------------*/

static void
yy_symbol_print (FILE *yyo,
                 yysymbol_kind_t yykind, YYSTYPE const * const yyvaluep)
{
  YYFPRINTF (yyo, "%s %s (",
             yykind < YYNTOKENS ? "token" : "nterm", yysymbol_name (yykind));

  yy_symbol_value_print (yyo, yykind, yyvaluep);
  YYFPRINTF (yyo, ")");
}

/*------------------------------------------------------------------.
| yy_stack_print -- Print the state stack from its BOTTOM up to its |
| TOP (included).                                                   |
`------------------------------------------------------------------*/

static void
yy_stack_print (yy_state_t *yybottom, yy_state_t *yytop)
{
  YYFPRINTF (stderr, "Stack now");
  for (; yybottom <= yytop; yybottom++)
    {
      int yybot = *yybottom;
      YYFPRINTF (stderr, " %d", yybot);
    }
  YYFPRINTF (stderr, "\n");
}

# define YY_STACK_PRINT(Bottom, Top)                            \
do {                                                            \
  if (yydebug)                                                  \
    yy_stack_print ((Bottom), (Top));                           \
} while (0)


/*------------------------------------------------.
| Report that the YYRULE is going to be reduced.  |
`------------------------------------------------*/

static void
yy_reduce_print (yy_state_t *yyssp, YYSTYPE *yyvsp,
                 int yyrule)
{
  int yylno = yyrline[yyrule];
  int yynrhs = yyr2[yyrule];
  int yyi;
  YYFPRINTF (stderr, "Reducing stack by rule %d (line %d):\n",
             yyrule - 1, yylno);
  /* The symbols being reduced.  */
  for (yyi = 0; yyi < yynrhs; yyi++)
    {
      YYFPRINTF (stderr, "   $%d = ", yyi + 1);
      yy_symbol_print (stderr,
                       YY_ACCESSING_SYMBOL (+yyssp[yyi + 1 - yynrhs]),
                       &yyvsp[(yyi + 1) - (yynrhs)]);
      YYFPRINTF (stderr, "\n");
    }
}

# define YY_REDUCE_PRINT(Rule)          \
do {                                    \
  if (yydebug)                          \
    yy_reduce_print (yyssp, yyvsp, Rule); \
} while (0)

/* Nonzero means print parse trace.  It is left uninitialized so that
   multiple parsers can coexist.  */
int yydebug;
#else /* !YYDEBUG */
# define YYDPRINTF(Args) ((void) 0)
# define YY_SYMBOL_PRINT(Title, Kind, Value, Location)
# define YY_STACK_PRINT(Bottom, Top)
# define YY_REDUCE_PRINT(Rule)
#endif /* !YYDEBUG */


/* YYINITDEPTH -- initial size of the parser's stacks.  */
#ifndef YYINITDEPTH
# define YYINITDEPTH 200
#endif

/* YYMAXDEPTH -- maximum size the stacks can grow to (effective only
   if the built-in stack extension method is used).

   Do not make this value too large; the results are undefined if
   YYSTACK_ALLOC_MAXIMUM < YYSTACK_BYTES (YYMAXDEPTH)
   evaluated with infinite-precision integer arithmetic.  */

#ifndef YYMAXDEPTH
# define YYMAXDEPTH 10000
#endif






/*-----------------------------------------------.
| Release the memory associated to this symbol.  |
`-----------------------------------------------*/

static void
yydestruct (const char *yymsg,
            yysymbol_kind_t yykind, YYSTYPE *yyvaluep)
{
  YY_USE (yyvaluep);
  if (!yymsg)
    yymsg = "Deleting";
  YY_SYMBOL_PRINT (yymsg, yykind, yyvaluep, yylocationp);

  YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN
  YY_USE (yykind);
  YY_IGNORE_MAYBE_UNINITIALIZED_END
}


/* Lookahead token kind.  */
int yychar;

/* The semantic value of the lookahead symbol.  */
YYSTYPE yylval;
/* Number of syntax errors so far.  */
int yynerrs;




/*----------.
| yyparse.  |
`----------*/

int
yyparse (void)
{
    yy_state_fast_t yystate = 0;
    /* Number of tokens to shift before error messages enabled.  */
    int yyerrstatus = 0;

    /* Refer to the stacks through separate pointers, to allow yyoverflow
       to reallocate them elsewhere.  */

    /* Their size.  */
    YYPTRDIFF_T yystacksize = YYINITDEPTH;

    /* The state stack: array, bottom, top.  */
    yy_state_t yyssa[YYINITDEPTH];
    yy_state_t *yyss = yyssa;
    yy_state_t *yyssp = yyss;

    /* The semantic value stack: array, bottom, top.  */
    YYSTYPE yyvsa[YYINITDEPTH];
    YYSTYPE *yyvs = yyvsa;
    YYSTYPE *yyvsp = yyvs;

  int yyn;
  /* The return value of yyparse.  */
  int yyresult;
  /* Lookahead symbol kind.  */
  yysymbol_kind_t yytoken = YYSYMBOL_YYEMPTY;
  /* The variables used to return semantic value and location from the
     action routines.  */
  YYSTYPE yyval;



#define YYPOPSTACK(N)   (yyvsp -= (N), yyssp -= (N))

  /* The number of symbols on the RHS of the reduced rule.
     Keep to zero when no symbol should be popped.  */
  int yylen = 0;

  YYDPRINTF ((stderr, "Starting parse\n"));

  yychar = YYEMPTY; /* Cause a token to be read.  */

  goto yysetstate;


/*------------------------------------------------------------.
| yynewstate -- push a new state, which is found in yystate.  |
`------------------------------------------------------------*/
yynewstate:
  /* In all cases, when you get here, the value and location stacks
     have just been pushed.  So pushing a state here evens the stacks.  */
  yyssp++;


/*--------------------------------------------------------------------.
| yysetstate -- set current state (the top of the stack) to yystate.  |
`--------------------------------------------------------------------*/
yysetstate:
  YYDPRINTF ((stderr, "Entering state %d\n", yystate));
  YY_ASSERT (0 <= yystate && yystate < YYNSTATES);
  YY_IGNORE_USELESS_CAST_BEGIN
  *yyssp = YY_CAST (yy_state_t, yystate);
  YY_IGNORE_USELESS_CAST_END
  YY_STACK_PRINT (yyss, yyssp);

  if (yyss + yystacksize - 1 <= yyssp)
#if !defined yyoverflow && !defined YYSTACK_RELOCATE
    YYNOMEM;
#else
    {
      /* Get the current used size of the three stacks, in elements.  */
      YYPTRDIFF_T yysize = yyssp - yyss + 1;

# if defined yyoverflow
      {
        /* Give user a chance to reallocate the stack.  Use copies of
           these so that the &'s don't force the real ones into
           memory.  */
        yy_state_t *yyss1 = yyss;
        YYSTYPE *yyvs1 = yyvs;

        /* Each stack pointer address is followed by the size of the
           data in use in that stack, in bytes.  This used to be a
           conditional around just the two extra args, but that might
           be undefined if yyoverflow is a macro.  */
        yyoverflow (YY_("memory exhausted"),
                    &yyss1, yysize * YYSIZEOF (*yyssp),
                    &yyvs1, yysize * YYSIZEOF (*yyvsp),
                    &yystacksize);
        yyss = yyss1;
        yyvs = yyvs1;
      }
# else /* defined YYSTACK_RELOCATE */
      /* Extend the stack our own way.  */
      if (YYMAXDEPTH <= yystacksize)
        YYNOMEM;
      yystacksize *= 2;
      if (YYMAXDEPTH < yystacksize)
        yystacksize = YYMAXDEPTH;

      {
        yy_state_t *yyss1 = yyss;
        union yyalloc *yyptr =
          YY_CAST (union yyalloc *,
                   YYSTACK_ALLOC (YY_CAST (YYSIZE_T, YYSTACK_BYTES (yystacksize))));
        if (! yyptr)
          YYNOMEM;
        YYSTACK_RELOCATE (yyss_alloc, yyss);
        YYSTACK_RELOCATE (yyvs_alloc, yyvs);
#  undef YYSTACK_RELOCATE
        if (yyss1 != yyssa)
          YYSTACK_FREE (yyss1);
      }
# endif

      yyssp = yyss + yysize - 1;
      yyvsp = yyvs + yysize - 1;

      YY_IGNORE_USELESS_CAST_BEGIN
      YYDPRINTF ((stderr, "Stack size increased to %ld\n",
                  YY_CAST (long, yystacksize)));
      YY_IGNORE_USELESS_CAST_END

      if (yyss + yystacksize - 1 <= yyssp)
        YYABORT;
    }
#endif /* !defined yyoverflow && !defined YYSTACK_RELOCATE */


  if (yystate == YYFINAL)
    YYACCEPT;

  goto yybackup;


/*-----------.
| yybackup.  |
`-----------*/
yybackup:
  /* Do appropriate processing given the current state.  Read a
     lookahead token if we need one and don't already have one.  */

  /* First try to decide what to do without reference to lookahead token.  */
  yyn = yypact[yystate];
  if (yypact_value_is_default (yyn))
    goto yydefault;

  /* Not known => get a lookahead token if don't already have one.  */

  /* YYCHAR is either empty, or end-of-input, or a valid lookahead.  */
  if (yychar == YYEMPTY)
    {
      YYDPRINTF ((stderr, "Reading a token\n"));
      yychar = yylex ();
    }

  if (yychar <= YYEOF)
    {
      yychar = YYEOF;
      yytoken = YYSYMBOL_YYEOF;
      YYDPRINTF ((stderr, "Now at end of input.\n"));
    }
  else if (yychar == YYerror)
    {
      /* The scanner already issued an error message, process directly
         to error recovery.  But do not keep the error token as
         lookahead, it is too special and may lead us to an endless
         loop in error recovery. */
      yychar = YYUNDEF;
      yytoken = YYSYMBOL_YYerror;
      goto yyerrlab1;
    }
  else
    {
      yytoken = YYTRANSLATE (yychar);
      YY_SYMBOL_PRINT ("Next token is", yytoken, &yylval, &yylloc);
    }

  /* If the proper action on seeing token YYTOKEN is to reduce or to
     detect an error, take that action.  */
  yyn += yytoken;
  if (yyn < 0 || YYLAST < yyn || yycheck[yyn] != yytoken)
    goto yydefault;
  yyn = yytable[yyn];
  if (yyn <= 0)
    {
      if (yytable_value_is_error (yyn))
        goto yyerrlab;
      yyn = -yyn;
      goto yyreduce;
    }

  /* Count tokens shifted since error; after three, turn off error
     status.  */
  if (yyerrstatus)
    yyerrstatus--;

  /* Shift the lookahead token.  */
  YY_SYMBOL_PRINT ("Shifting", yytoken, &yylval, &yylloc);
  yystate = yyn;
  YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN
  *++yyvsp = yylval;
  YY_IGNORE_MAYBE_UNINITIALIZED_END

  /* Discard the shifted token.  */
  yychar = YYEMPTY;
  goto yynewstate;


/*-----------------------------------------------------------.
| yydefault -- do the default action for the current state.  |
`-----------------------------------------------------------*/
yydefault:
  yyn = yydefact[yystate];
  if (yyn == 0)
    goto yyerrlab;
  goto yyreduce;


/*-----------------------------.
| yyreduce -- do a reduction.  |
`-----------------------------*/
yyreduce:
  /* yyn is the number of a rule to reduce with.  */
  yylen = yyr2[yyn];

  /* If YYLEN is nonzero, implement the default value of the action:
     '$$ = $1'.

     Otherwise, the following line sets YYVAL to garbage.
     This behavior is undocumented and Bison
     users should not rely upon it.  Assigning to YYVAL
     unconditionally makes the parser a bit smaller, and it avoids a
     GCC warning that YYVAL may be used uninitialized.  */
  yyval = yyvsp[1-yylen];


  YY_REDUCE_PRINT (yyn);
  switch (yyn)
    {
  case 2: /* programa: funciones main_func  */
#line 176 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        fprintf(ftrad, "%s%s\nif __name__ == '__main__':\n    main()\n", (yyvsp[-1].str), (yyvsp[0].str));
        free_str((yyvsp[-1].str)); free_str((yyvsp[0].str));
    }
#line 1505 "semantico.tab.c"
    break;

  case 3: /* main_func: tipo MAIN_ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE  */
#line 184 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-6].str), (yyvsp[-7].str), KIND_MAIN, yylineno);
        indent_level = 1;
        char *func_body = indent_lines((yyvsp[-1].str));
        indent_level = 0;
        fprintf(ftrad, "def main():\n%s\n", func_body);
        (yyval.str) = strdup("");
        free_str((yyvsp[-1].str)); free(func_body); free_str((yyvsp[-7].str)); free_str((yyvsp[-6].str)); free_str((yyvsp[-4].str));
    }
#line 1519 "semantico.tab.c"
    break;

  case 4: /* main_func: INT MAIN_ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE  */
#line 194 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-6].str), "int", KIND_MAIN, yylineno);
        indent_level = 1;
        char *func_body = indent_lines((yyvsp[-1].str));
        indent_level = 0;
        fprintf(ftrad, "def main():\n%s\n", func_body);
        (yyval.str) = strdup("");
        free_str((yyvsp[-1].str)); free(func_body); free_str((yyvsp[-6].str)); free_str((yyvsp[-4].str));
    }
#line 1533 "semantico.tab.c"
    break;

  case 5: /* funciones: %empty  */
#line 206 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 1539 "semantico.tab.c"
    break;

  case 6: /* funciones: funciones funcion  */
#line 207 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                        { (yyval.str) = concat_strings((yyvsp[-1].str), (yyvsp[0].str)); free_str((yyvsp[-1].str)); free_str((yyvsp[0].str)); }
#line 1545 "semantico.tab.c"
    break;

  case 7: /* funcion: tipo ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE  */
#line 212 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-6].str), (yyvsp[-7].str), KIND_FUNCTION, yylineno);
        indent_level = 1;
        char *func_body = indent_lines((yyvsp[-1].str));
        indent_level = 0;
        fprintf(ftrad, "def %s(%s):\n%s\n", (yyvsp[-6].str), (yyvsp[-4].str)[0] ? (yyvsp[-4].str) : "", func_body);
        (yyval.str) = strdup("");
        free_str((yyvsp[-7].str)); free_str((yyvsp[-6].str)); free_str((yyvsp[-4].str)); free_str((yyvsp[-1].str)); free(func_body);
    }
#line 1559 "semantico.tab.c"
    break;

  case 8: /* funcion: VOID ID LPAREN parametro_list RPAREN LBRACE stmts RBRACE  */
#line 222 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-6].str), "void", KIND_FUNCTION, yylineno);
        indent_level = 1;
        char *func_body = indent_lines((yyvsp[-1].str));
        indent_level = 0;
        fprintf(ftrad, "def %s(%s):\n%s\n", (yyvsp[-6].str), (yyvsp[-4].str)[0] ? (yyvsp[-4].str) : "", func_body);
        (yyval.str) = strdup("");
        free_str((yyvsp[-6].str)); free_str((yyvsp[-4].str)); free_str((yyvsp[-1].str)); free(func_body);
    }
#line 1573 "semantico.tab.c"
    break;

  case 9: /* parametro_list: %empty  */
#line 234 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 1579 "semantico.tab.c"
    break;

  case 10: /* parametro_list: parametro  */
#line 235 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                { (yyval.str) = (yyvsp[0].str); }
#line 1585 "semantico.tab.c"
    break;

  case 11: /* parametro_list: parametro_list COMMA parametro  */
#line 237 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 3);
        sprintf(buf, "%s, %s", (yyvsp[-2].str), (yyvsp[0].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free_str((yyvsp[0].str));
    }
#line 1596 "semantico.tab.c"
    break;

  case 12: /* parametro: tipo ID  */
#line 247 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[0].str), (yyvsp[-1].str), KIND_PARAM, yylineno);
        (yyval.str) = strdup((yyvsp[0].str));
        free_str((yyvsp[-1].str)); free_str((yyvsp[0].str));
    }
#line 1606 "semantico.tab.c"
    break;

  case 13: /* parametro: tipo ID LBRACKET RBRACKET  */
#line 253 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-2].str), dupfmt("%s[]", (yyvsp[-3].str)), KIND_PARAM, yylineno);
        (yyval.str) = strdup((yyvsp[-2].str));
        free_str((yyvsp[-3].str)); free_str((yyvsp[-2].str));
    }
#line 1616 "semantico.tab.c"
    break;

  case 14: /* parametro: tipo ID LBRACKET expression RBRACKET  */
#line 259 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-3].str), dupfmt("%s[]", (yyvsp[-4].str)), KIND_PARAM, yylineno);
        (yyval.str) = strdup((yyvsp[-3].str));
        free_str((yyvsp[-4].str)); free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str));
    }
#line 1626 "semantico.tab.c"
    break;

  case 15: /* arg_list: %empty  */
#line 267 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 1632 "semantico.tab.c"
    break;

  case 16: /* arg_list: expression  */
#line 268 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                 { (yyval.str) = (yyvsp[0].str); }
#line 1638 "semantico.tab.c"
    break;

  case 17: /* arg_list: arg_list COMMA expression  */
#line 270 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 3);
        sprintf(buf, "%s, %s", (yyvsp[-2].str), (yyvsp[0].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free_str((yyvsp[0].str));
    }
#line 1649 "semantico.tab.c"
    break;

  case 18: /* stmts: %empty  */
#line 279 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 1655 "semantico.tab.c"
    break;

  case 19: /* stmts: stmts stmt  */
#line 280 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                 { char *buf = malloc(strlen((yyvsp[-1].str)) + strlen((yyvsp[0].str)) + 1); sprintf(buf, "%s%s", (yyvsp[-1].str), (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[-1].str)); free_str((yyvsp[0].str)); }
#line 1661 "semantico.tab.c"
    break;

  case 20: /* stmt: ID LPAREN arg_list RPAREN SEMICOLON  */
#line 285 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-4].str)) + strlen((yyvsp[-2].str)) + 10);
        sprintf(buf, "%s%s(%s)\n", ind, (yyvsp[-4].str), (yyvsp[-2].str));
        (yyval.str) = buf;
        free_str((yyvsp[-4].str)); free_str((yyvsp[-2].str)); free(ind);
    }
#line 1673 "semantico.tab.c"
    break;

  case 21: /* stmt: tipo ID ASSIGN expression SEMICOLON  */
#line 293 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-3].str), (yyvsp[-4].str), KIND_VAR, yylineno);
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 10);
        sprintf(buf, "%s%s = %s\n", ind, (yyvsp[-3].str), (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-4].str)); free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1686 "semantico.tab.c"
    break;

  case 22: /* stmt: tipo lista_ids SEMICOLON  */
#line 302 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-1].str)) + 20);
        sprintf(buf, "%s%s = None\n", ind, (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1698 "semantico.tab.c"
    break;

  case 23: /* stmt: ID ASSIGN expression SEMICOLON  */
#line 310 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 10);
        sprintf(buf, "%s%s = %s\n", ind, (yyvsp[-3].str), (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1710 "semantico.tab.c"
    break;

  case 24: /* stmt: PRINTF LPAREN arg_list RPAREN SEMICOLON  */
#line 318 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-2].str)) + 20);
        sprintf(buf, "%sprint(%s)\n", ind, (yyvsp[-2].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free(ind);
    }
#line 1722 "semantico.tab.c"
    break;

  case 25: /* stmt: SCANF LPAREN STRING COMMA AMPERSAND ID RPAREN SEMICOLON  */
#line 326 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-2].str)) + 50);
        sprintf(buf, "%s%s = input()  # scanf traducido\n", ind, (yyvsp[-2].str));
        (yyval.str) = buf;
        free_str((yyvsp[-5].str)); free_str((yyvsp[-2].str)); free(ind);
    }
#line 1734 "semantico.tab.c"
    break;

  case 26: /* stmt: SCANF LPAREN arg_list RPAREN SEMICOLON  */
#line 334 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 100);
        sprintf(buf, "%s# scanf() no completamente soportado - usar input()\n", ind);
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free(ind);
    }
#line 1746 "semantico.tab.c"
    break;

  case 27: /* stmt: RETURN expression_list SEMICOLON  */
#line 342 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-1].str)) + 20);
        sprintf(buf, "%sreturn %s\n", ind, (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-1].str)); free(ind);
    }
#line 1758 "semantico.tab.c"
    break;

  case 28: /* stmt: RETURN SEMICOLON  */
#line 350 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 10);
        sprintf(buf, "%sreturn\n", ind);
        (yyval.str) = buf;
        free(ind);
    }
#line 1770 "semantico.tab.c"
    break;

  case 29: /* stmt: IF LPAREN expression RPAREN LBRACE stmts RBRACE else_stmt  */
#line 358 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        indent_level++;
        char *if_body = indent_lines((yyvsp[-2].str));
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-5].str)) + strlen(if_body) + strlen((yyvsp[0].str)) + 50);
        sprintf(buf, "%sif %s:\n%s%s", ind, (yyvsp[-5].str), if_body, (yyvsp[0].str));
        (yyval.str) = buf;
        free_str((yyvsp[-5].str)); free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); free(ind); free(if_body);
    }
#line 1785 "semantico.tab.c"
    break;

  case 30: /* stmt: WHILE LPAREN expression RPAREN LBRACE stmts RBRACE  */
#line 369 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        indent_level++;
        char *while_body = indent_lines((yyvsp[-1].str));
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-4].str)) + strlen(while_body) + 30);
        sprintf(buf, "%swhile %s:\n%s", ind, (yyvsp[-4].str), while_body);
        (yyval.str) = buf;
        free_str((yyvsp[-4].str)); free_str((yyvsp[-1].str)); free(ind); free(while_body);
    }
#line 1800 "semantico.tab.c"
    break;

  case 31: /* stmt: FOR LPAREN for_init SEMICOLON expression SEMICOLON for_update RPAREN LBRACE stmts RBRACE  */
#line 380 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        indent_level++;
        char *for_body = indent_lines((yyvsp[-1].str));
        char *update_line = indent_lines((yyvsp[-4].str));
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-8].str)) + strlen((yyvsp[-6].str)) + strlen(for_body) + strlen(update_line) + 100);
        sprintf(buf, "%s%s\n%swhile %s:\n%s%s", ind, (yyvsp[-8].str), ind, (yyvsp[-6].str), for_body, update_line);
        (yyval.str) = buf;
        free_str((yyvsp[-8].str)); free_str((yyvsp[-6].str)); free_str((yyvsp[-4].str)); free_str((yyvsp[-1].str)); free(ind); free(for_body); free(update_line);
    }
#line 1816 "semantico.tab.c"
    break;

  case 32: /* stmt: DO LBRACE stmts RBRACE WHILE LPAREN expression RPAREN SEMICOLON  */
#line 392 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        indent_level++;
        char *do_body = indent_lines((yyvsp[-6].str));
        char *cond_ind = indent();
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen(do_body) + strlen((yyvsp[-2].str)) + strlen(cond_ind) + 100);
        sprintf(buf, "%swhile True:\n%s%sif not (%s):\n%s    break\n", ind, do_body, cond_ind, (yyvsp[-2].str), cond_ind);
        (yyval.str) = buf;
        free_str((yyvsp[-6].str)); free_str((yyvsp[-2].str)); free(ind); free(do_body); free(cond_ind);
    }
#line 1832 "semantico.tab.c"
    break;

  case 33: /* stmt: BREAK SEMICOLON  */
#line 404 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 10);
        sprintf(buf, "%sbreak\n", ind);
        (yyval.str) = buf;
        free(ind);
    }
#line 1844 "semantico.tab.c"
    break;

  case 34: /* stmt: CONTINUE SEMICOLON  */
#line 412 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + 15);
        sprintf(buf, "%scontinue\n", ind);
        (yyval.str) = buf;
        free(ind);
    }
#line 1856 "semantico.tab.c"
    break;

  case 35: /* stmt: LBRACE stmts RBRACE  */
#line 419 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                          { (yyval.str) = (yyvsp[-1].str); }
#line 1862 "semantico.tab.c"
    break;

  case 36: /* stmt: ID INC SEMICOLON  */
#line 421 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-2].str)) + 20);
        sprintf(buf, "%s%s += 1\n", ind, (yyvsp[-2].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free(ind);
    }
#line 1874 "semantico.tab.c"
    break;

  case 37: /* stmt: ID DEC SEMICOLON  */
#line 429 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-2].str)) + 20);
        sprintf(buf, "%s%s -= 1\n", ind, (yyvsp[-2].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free(ind);
    }
#line 1886 "semantico.tab.c"
    break;

  case 38: /* stmt: factor ASSIGN expression SEMICOLON  */
#line 437 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 10);
        sprintf(buf, "%s%s = %s\n", ind, (yyvsp[-3].str), (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1898 "semantico.tab.c"
    break;

  case 39: /* stmt: tipo var_list SEMICOLON  */
#line 445 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-1].str)) + 20);
        sprintf(buf, "%s%s\n", ind, (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1910 "semantico.tab.c"
    break;

  case 40: /* stmt: tipo ID LBRACKET NUM RBRACKET ASSIGN LBRACE init_list RBRACE SEMICOLON  */
#line 453 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-8].str), dupfmt("%s[]", (yyvsp[-9].str)), KIND_VAR, yylineno);
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-8].str)) + strlen((yyvsp[-2].str)) + 20);
        sprintf(buf, "%s%s = [%s]\n", ind, (yyvsp[-8].str), (yyvsp[-2].str));
        (yyval.str) = buf;
        free_str((yyvsp[-9].str)); free_str((yyvsp[-8].str)); free_str((yyvsp[-6].str)); free_str((yyvsp[-2].str)); free(ind);
    }
#line 1923 "semantico.tab.c"
    break;

  case 41: /* stmt: ID MQ expression SEMICOLON  */
#line 462 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 20);
        sprintf(buf, "%s%s += %s\n", ind, (yyvsp[-3].str), (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1935 "semantico.tab.c"
    break;

  case 42: /* stmt: ID MEQ expression SEMICOLON  */
#line 470 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        char *buf = malloc(strlen(ind) + strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 20);
        sprintf(buf, "%s%s -= %s\n", ind, (yyvsp[-3].str), (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); free(ind);
    }
#line 1947 "semantico.tab.c"
    break;

  case 43: /* init_list: expression  */
#line 479 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                 { (yyval.str) = (yyvsp[0].str); }
#line 1953 "semantico.tab.c"
    break;

  case 44: /* init_list: init_list COMMA expression  */
#line 480 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                                 { char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 3); sprintf(buf, "%s, %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 1959 "semantico.tab.c"
    break;

  case 45: /* var_list: ID  */
#line 485 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[0].str), "unknown", KIND_VAR, yylineno);
        char *buf = malloc(strlen((yyvsp[0].str)) + 10);
        sprintf(buf, "%s = None", (yyvsp[0].str));
        (yyval.str) = buf;
        free_str((yyvsp[0].str));
    }
#line 1971 "semantico.tab.c"
    break;

  case 46: /* var_list: ID LBRACKET NUM RBRACKET  */
#line 493 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[-3].str), "array", KIND_VAR, yylineno);
        char *buf = malloc(strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 20);
        sprintf(buf, "%s = [None] * %s", (yyvsp[-3].str), (yyvsp[-1].str));
        (yyval.str) = buf;
        free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str));
    }
#line 1983 "semantico.tab.c"
    break;

  case 47: /* var_list: var_list COMMA ID  */
#line 501 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        insert_symbol((yyvsp[0].str), "unknown", KIND_VAR, yylineno);
        char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 15);
        sprintf(buf, "%s\n%s = None", (yyvsp[-2].str), (yyvsp[0].str));
        (yyval.str) = buf;
        free_str((yyvsp[-2].str)); free_str((yyvsp[0].str));
    }
#line 1995 "semantico.tab.c"
    break;

  case 49: /* expression_list: expression_list COMMA expression  */
#line 512 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                                       { char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 3); sprintf(buf, "%s, %s", (yyvsp[-2].str), (yyvsp[0].str)); free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); (yyval.str) = buf; }
#line 2001 "semantico.tab.c"
    break;

  case 50: /* lista_ids: ID  */
#line 516 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
         { insert_symbol((yyvsp[0].str), "unknown", KIND_VAR, yylineno); (yyval.str) = strdup((yyvsp[0].str)); free_str((yyvsp[0].str)); }
#line 2007 "semantico.tab.c"
    break;

  case 51: /* lista_ids: lista_ids COMMA ID  */
#line 517 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                         { insert_symbol((yyvsp[0].str), "unknown", KIND_VAR, yylineno); char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 15); sprintf(buf, "%s\n%s = None", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2013 "semantico.tab.c"
    break;

  case 52: /* else_stmt: %empty  */
#line 521 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 2019 "semantico.tab.c"
    break;

  case 53: /* else_stmt: ELSE LBRACE stmts RBRACE  */
#line 523 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
    {
        char *ind = indent();
        indent_level++;
        char *else_body = indent_lines((yyvsp[-1].str));
        indent_level--;
        char *buf = malloc(strlen(ind) + strlen(else_body) + 20);
        sprintf(buf, "%selse:\n%s", ind, else_body);
        (yyval.str) = buf;
        free_str((yyvsp[-1].str)); free(ind); free(else_body);
    }
#line 2034 "semantico.tab.c"
    break;

  case 54: /* for_init: tipo ID ASSIGN expression  */
#line 536 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                                { insert_symbol((yyvsp[-2].str), (yyvsp[-3].str), KIND_VAR, yylineno); (yyval.str) = dupfmt("%s = %s", (yyvsp[-2].str), (yyvsp[0].str)); free_str((yyvsp[-3].str)); free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2040 "semantico.tab.c"
    break;

  case 55: /* for_init: ID ASSIGN expression  */
#line 537 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                           { (yyval.str) = dupfmt("%s = %s", (yyvsp[-2].str), (yyvsp[0].str)); free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2046 "semantico.tab.c"
    break;

  case 56: /* for_init: %empty  */
#line 538 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 2052 "semantico.tab.c"
    break;

  case 57: /* for_update: ID INC  */
#line 542 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { (yyval.str) = dupfmt("%s += 1", (yyvsp[-1].str)); free_str((yyvsp[-1].str)); }
#line 2058 "semantico.tab.c"
    break;

  case 58: /* for_update: ID DEC  */
#line 543 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { (yyval.str) = dupfmt("%s -= 1", (yyvsp[-1].str)); free_str((yyvsp[-1].str)); }
#line 2064 "semantico.tab.c"
    break;

  case 59: /* for_update: ID ASSIGN expression  */
#line 544 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                           { (yyval.str) = dupfmt("%s = %s", (yyvsp[-2].str), (yyvsp[0].str)); free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2070 "semantico.tab.c"
    break;

  case 60: /* for_update: %empty  */
#line 545 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                   { (yyval.str) = strdup(""); }
#line 2076 "semantico.tab.c"
    break;

  case 61: /* expression: logic  */
#line 549 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
            { (yyval.str) = (yyvsp[0].str); }
#line 2082 "semantico.tab.c"
    break;

  case 62: /* expression: expression OR logic  */
#line 550 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                          { char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 7); sprintf(buf, "%s or %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2088 "semantico.tab.c"
    break;

  case 63: /* logic: rel  */
#line 554 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
          { (yyval.str) = (yyvsp[0].str); }
#line 2094 "semantico.tab.c"
    break;

  case 64: /* logic: logic AND rel  */
#line 555 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                    { char *buf = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 8); sprintf(buf, "%s and %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2100 "semantico.tab.c"
    break;

  case 65: /* rel: add  */
#line 559 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
          { (yyval.str) = (yyvsp[0].str); }
#line 2106 "semantico.tab.c"
    break;

  case 66: /* rel: add EQ add  */
#line 560 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                 { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s == %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2112 "semantico.tab.c"
    break;

  case 67: /* rel: add NEQ add  */
#line 561 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                  { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s != %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2118 "semantico.tab.c"
    break;

  case 68: /* rel: add LT add  */
#line 562 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                 { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s < %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2124 "semantico.tab.c"
    break;

  case 69: /* rel: add GT add  */
#line 563 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                 { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s > %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2130 "semantico.tab.c"
    break;

  case 70: /* rel: add LEQ add  */
#line 564 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                  { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s <= %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2136 "semantico.tab.c"
    break;

  case 71: /* rel: add GEQ add  */
#line 565 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                  { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s >= %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2142 "semantico.tab.c"
    break;

  case 72: /* add: mult  */
#line 569 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
           { (yyval.str) = (yyvsp[0].str); }
#line 2148 "semantico.tab.c"
    break;

  case 73: /* add: add PLUS mult  */
#line 570 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                    { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s + %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2154 "semantico.tab.c"
    break;

  case 74: /* add: add MINUS mult  */
#line 571 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                     { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s - %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2160 "semantico.tab.c"
    break;

  case 75: /* mult: unary  */
#line 575 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
            { (yyval.str) = (yyvsp[0].str); }
#line 2166 "semantico.tab.c"
    break;

  case 76: /* mult: mult MULT unary  */
#line 576 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                      { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s * %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2172 "semantico.tab.c"
    break;

  case 77: /* mult: mult DIV unary  */
#line 577 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                     { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s / %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2178 "semantico.tab.c"
    break;

  case 78: /* mult: mult MOD unary  */
#line 578 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                     { char *b = malloc(strlen((yyvsp[-2].str)) + strlen((yyvsp[0].str)) + 6); sprintf(b, "%s %% %s", (yyvsp[-2].str), (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[-2].str)); free_str((yyvsp[0].str)); }
#line 2184 "semantico.tab.c"
    break;

  case 79: /* unary: factor  */
#line 582 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { (yyval.str) = (yyvsp[0].str); }
#line 2190 "semantico.tab.c"
    break;

  case 80: /* unary: NOT unary  */
#line 583 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                { char *b = malloc(strlen((yyvsp[0].str)) + 6); sprintf(b, "not %s", (yyvsp[0].str)); (yyval.str) = b; free_str((yyvsp[0].str)); }
#line 2196 "semantico.tab.c"
    break;

  case 81: /* unary: INC ID  */
#line 584 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { char *buf = malloc(strlen((yyvsp[0].str)) + 20); sprintf(buf, "%s + 1", (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[0].str)); }
#line 2202 "semantico.tab.c"
    break;

  case 82: /* unary: DEC ID  */
#line 585 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { char *buf = malloc(strlen((yyvsp[0].str)) + 20); sprintf(buf, "%s - 1", (yyvsp[0].str)); (yyval.str) = buf; free_str((yyvsp[0].str)); }
#line 2208 "semantico.tab.c"
    break;

  case 83: /* factor: NUM  */
#line 589 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
          { (yyval.str) = strdup((yyvsp[0].str)); free_str((yyvsp[0].str)); }
#line 2214 "semantico.tab.c"
    break;

  case 84: /* factor: ID  */
#line 590 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
         { (yyval.str) = strdup((yyvsp[0].str)); free_str((yyvsp[0].str)); }
#line 2220 "semantico.tab.c"
    break;

  case 85: /* factor: STRING  */
#line 591 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { (yyval.str) = strdup((yyvsp[0].str)); free_str((yyvsp[0].str)); }
#line 2226 "semantico.tab.c"
    break;

  case 86: /* factor: CARACTER  */
#line 592 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
               { (yyval.str) = strdup((yyvsp[0].str)); free_str((yyvsp[0].str)); }
#line 2232 "semantico.tab.c"
    break;

  case 87: /* factor: ID LPAREN arg_list RPAREN  */
#line 593 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                                { char *buf = malloc(strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 10); sprintf(buf, "%s(%s)", (yyvsp[-3].str), (yyvsp[-1].str)); (yyval.str) = buf; free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); }
#line 2238 "semantico.tab.c"
    break;

  case 88: /* factor: LPAREN expression RPAREN  */
#line 594 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                               { char *b = malloc(strlen((yyvsp[-1].str)) + 3); sprintf(b, "(%s)", (yyvsp[-1].str)); (yyval.str) = b; free_str((yyvsp[-1].str)); }
#line 2244 "semantico.tab.c"
    break;

  case 89: /* factor: ID LBRACKET expression RBRACKET  */
#line 595 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                                      { char *buf = malloc(strlen((yyvsp[-3].str)) + strlen((yyvsp[-1].str)) + 4); sprintf(buf, "%s[%s]", (yyvsp[-3].str), (yyvsp[-1].str)); (yyval.str) = buf; free_str((yyvsp[-3].str)); free_str((yyvsp[-1].str)); }
#line 2250 "semantico.tab.c"
    break;

  case 90: /* tipo: INT  */
#line 599 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
          { (yyval.str) = strdup("int"); }
#line 2256 "semantico.tab.c"
    break;

  case 91: /* tipo: FLOAT  */
#line 600 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
            { (yyval.str) = strdup("float"); }
#line 2262 "semantico.tab.c"
    break;

  case 92: /* tipo: CHAR  */
#line 601 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
           { (yyval.str) = strdup("char"); }
#line 2268 "semantico.tab.c"
    break;

  case 93: /* tipo: VOID  */
#line 602 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
           { (yyval.str) = strdup("void"); }
#line 2274 "semantico.tab.c"
    break;

  case 94: /* tipo: DOUBLE  */
#line 603 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
             { (yyval.str) = strdup("double"); }
#line 2280 "semantico.tab.c"
    break;

  case 95: /* tipo: BOOL  */
#line 604 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
           { (yyval.str) = strdup("bool"); }
#line 2286 "semantico.tab.c"
    break;

  case 96: /* tipo: STRING_TYPE  */
#line 605 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"
                  { (yyval.str) = strdup("str"); }
#line 2292 "semantico.tab.c"
    break;


#line 2296 "semantico.tab.c"

      default: break;
    }
  /* User semantic actions sometimes alter yychar, and that requires
     that yytoken be updated with the new translation.  We take the
     approach of translating immediately before every use of yytoken.
     One alternative is translating here after every semantic action,
     but that translation would be missed if the semantic action invokes
     YYABORT, YYACCEPT, or YYERROR immediately after altering yychar or
     if it invokes YYBACKUP.  In the case of YYABORT or YYACCEPT, an
     incorrect destructor might then be invoked immediately.  In the
     case of YYERROR or YYBACKUP, subsequent parser actions might lead
     to an incorrect destructor call or verbose syntax error message
     before the lookahead is translated.  */
  YY_SYMBOL_PRINT ("-> $$ =", YY_CAST (yysymbol_kind_t, yyr1[yyn]), &yyval, &yyloc);

  YYPOPSTACK (yylen);
  yylen = 0;

  *++yyvsp = yyval;

  /* Now 'shift' the result of the reduction.  Determine what state
     that goes to, based on the state we popped back to and the rule
     number reduced by.  */
  {
    const int yylhs = yyr1[yyn] - YYNTOKENS;
    const int yyi = yypgoto[yylhs] + *yyssp;
    yystate = (0 <= yyi && yyi <= YYLAST && yycheck[yyi] == *yyssp
               ? yytable[yyi]
               : yydefgoto[yylhs]);
  }

  goto yynewstate;


/*--------------------------------------.
| yyerrlab -- here on detecting error.  |
`--------------------------------------*/
yyerrlab:
  /* Make sure we have latest lookahead translation.  See comments at
     user semantic actions for why this is necessary.  */
  yytoken = yychar == YYEMPTY ? YYSYMBOL_YYEMPTY : YYTRANSLATE (yychar);
  /* If not already recovering from an error, report this error.  */
  if (!yyerrstatus)
    {
      ++yynerrs;
      yyerror (YY_("syntax error"));
    }

  if (yyerrstatus == 3)
    {
      /* If just tried and failed to reuse lookahead token after an
         error, discard it.  */

      if (yychar <= YYEOF)
        {
          /* Return failure if at end of input.  */
          if (yychar == YYEOF)
            YYABORT;
        }
      else
        {
          yydestruct ("Error: discarding",
                      yytoken, &yylval);
          yychar = YYEMPTY;
        }
    }

  /* Else will try to reuse lookahead token after shifting the error
     token.  */
  goto yyerrlab1;


/*---------------------------------------------------.
| yyerrorlab -- error raised explicitly by YYERROR.  |
`---------------------------------------------------*/
yyerrorlab:
  /* Pacify compilers when the user code never invokes YYERROR and the
     label yyerrorlab therefore never appears in user code.  */
  if (0)
    YYERROR;
  ++yynerrs;

  /* Do not reclaim the symbols of the rule whose action triggered
     this YYERROR.  */
  YYPOPSTACK (yylen);
  yylen = 0;
  YY_STACK_PRINT (yyss, yyssp);
  yystate = *yyssp;
  goto yyerrlab1;


/*-------------------------------------------------------------.
| yyerrlab1 -- common code for both syntax error and YYERROR.  |
`-------------------------------------------------------------*/
yyerrlab1:
  yyerrstatus = 3;      /* Each real token shifted decrements this.  */

  /* Pop stack until we find a state that shifts the error token.  */
  for (;;)
    {
      yyn = yypact[yystate];
      if (!yypact_value_is_default (yyn))
        {
          yyn += YYSYMBOL_YYerror;
          if (0 <= yyn && yyn <= YYLAST && yycheck[yyn] == YYSYMBOL_YYerror)
            {
              yyn = yytable[yyn];
              if (0 < yyn)
                break;
            }
        }

      /* Pop the current state because it cannot handle the error token.  */
      if (yyssp == yyss)
        YYABORT;


      yydestruct ("Error: popping",
                  YY_ACCESSING_SYMBOL (yystate), yyvsp);
      YYPOPSTACK (1);
      yystate = *yyssp;
      YY_STACK_PRINT (yyss, yyssp);
    }

  YY_IGNORE_MAYBE_UNINITIALIZED_BEGIN
  *++yyvsp = yylval;
  YY_IGNORE_MAYBE_UNINITIALIZED_END


  /* Shift the error token.  */
  YY_SYMBOL_PRINT ("Shifting", YY_ACCESSING_SYMBOL (yyn), yyvsp, yylsp);

  yystate = yyn;
  goto yynewstate;


/*-------------------------------------.
| yyacceptlab -- YYACCEPT comes here.  |
`-------------------------------------*/
yyacceptlab:
  yyresult = 0;
  goto yyreturnlab;


/*-----------------------------------.
| yyabortlab -- YYABORT comes here.  |
`-----------------------------------*/
yyabortlab:
  yyresult = 1;
  goto yyreturnlab;


/*-----------------------------------------------------------.
| yyexhaustedlab -- YYNOMEM (memory exhaustion) comes here.  |
`-----------------------------------------------------------*/
yyexhaustedlab:
  yyerror (YY_("memory exhausted"));
  yyresult = 2;
  goto yyreturnlab;


/*----------------------------------------------------------.
| yyreturnlab -- parsing is finished, clean up and return.  |
`----------------------------------------------------------*/
yyreturnlab:
  if (yychar != YYEMPTY)
    {
      /* Make sure we have latest lookahead translation.  See comments at
         user semantic actions for why this is necessary.  */
      yytoken = YYTRANSLATE (yychar);
      yydestruct ("Cleanup: discarding lookahead",
                  yytoken, &yylval);
    }
  /* Do not reclaim the symbols of the rule whose action triggered
     this YYABORT or YYACCEPT.  */
  YYPOPSTACK (yylen);
  YY_STACK_PRINT (yyss, yyssp);
  while (yyssp != yyss)
    {
      yydestruct ("Cleanup: popping",
                  YY_ACCESSING_SYMBOL (+*yyssp), yyvsp);
      YYPOPSTACK (1);
    }
#ifndef yyoverflow
  if (yyss != yyssa)
    YYSTACK_FREE (yyss);
#endif

  return yyresult;
}

#line 608 "C:/Users/maneg/OneDrive/Escritorio/Mi_Compilador/Archivo_Pruebas/Analizador_Semantico/SemanticoFinalBison/semantico/semantico.y"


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
