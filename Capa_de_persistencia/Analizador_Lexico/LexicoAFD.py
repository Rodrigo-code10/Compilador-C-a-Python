import re

class Analizador:
    def __init__(self):
        self.Letra=re.compile(r"[A-Za-z_]")
        self.Digito=re.compile(r"[0-9]")
        self.Alfabeto=re.compile(r"[A-Za-z0-9+\-/*%=<>!&|()[\]{};?.\t:,\"'^~ $#_\\]")

        self.reservadas = {
            'float'	   : 'float',
            'int'      : 'int',
            'char'     : 'char',
            'short'    : 'short',
            'long'	   : 'long',
            'double'   : 'double',
            'signed'   : 'signed',
            'unsigned' : 'unsigned', 
            'include'  : 'include', 
            'struct'   : 'struct',
            'union'    : 'union',
            'enum'	   : 'enum',
            'main'	   : 'main',
            'printf'   : 'printf',
            'scanf'    : 'scanf',	
            'return'   : 'return',
            'if'	   : 'if',
            'else'	   : 'else',
            'switch'   : 'switch',
            'case'     : 'case',
            'default'  : 'default',
            'for'      : 'for',
            'while'	   : 'while',
            'do'       : 'do',
            'break'	   : 'break',
            'continue' : 'continue',
            'true'     : 'true',
            'false'	   : 'false',
            'goto'	   : 'goto',
            'sizeof'   : 'sizeof',
            'volatile' : 'volatile',
            'malloc'   : 'malloc',
            'auto'	   : 'auto',
            'register' : 'register',
            'static'   : 'static',
            'extern'   : 'extern',
            'typedef'  : 'typedef',
            'const'	   : 'const',
            'restrict' : 'restrict',	
            'void'	   : 'void'
        }
        
        self.EI=0

        self.EA=self.EI

        self.linea=1

        self.simbolos=[]

        self.errores=[]

        self.TiraTokens=[]

        self.TablaT = [
            [0, 'Letra', 1],
            [0, 'Digito', 2],
            [0, '+', 5],
            [0, '-', 8],
            [0, '/', 18],
            [0, '*', 12],
            [0, '%', 20],
            [0, '=', 22],
            [0, '<', 24],
            [0, '>', 28],
            [0, '!', 39],
            [0, '&', 49],
            [0, '|', 52],
            [0, '(', 43],
            [0, ')', 44],
            [0, '[', 45],
            [0, ']', 46],
            [0, '{', 47],
            [0, '}', 48],
            [0, ';', 42],
            [0, '?', 60],
            [0, '.', 41],
            [0, ':', 38],
            [0, '"', 35],
            [0, "'", 32],
            [0, '^', 55],
            [0, '~', 57],
            [0, '$', 58],
            [0, '#', 59],
            [0, '_', 61],
            [0, '\\', 62], 
            [0, ',', 77],  
            [1, 'Letra', 1],
            [1, 'Digito', 1],
            [2, 'Digito', 2],
            [2, '.', 3],
            [3, 'Digito', 4],
            [4, 'Digito', 4],
            [5, '+', 7],
            [5, '=', 6],
            [8, '-', 11],
            [8, '=', 9],
            [8, '>', 10],
            [12, '*', 13],
            [12, '=', 14],
            [18, '=', 19], 
            [18, '/', 15], 
            [18, '*', 16], 
            [15, 'Alfabeto', 15], 
            [16, 'Alfabeto', 16], 
            [16, '*', 17],
            [17, '/', 76],
            [17, '*', 17],
            [17, 'Alfabeto', 16],
            [20, '=', 21],
            [22, '=', 23],
            [24, '=', 25],
            [24, '<', 26],
            [26, '=', 27],
            [28, '=', 29],
            [28, '>', 30],
            [30, '=', 31], 
            [32, 'Alfabeto', 33],
            [33, "'", 34],
            [35, 'Alfabeto', 36],
            [36, '"', 37],
            [36, 'Alfabeto', 36],
            [39, '=', 40], 
            [49, '=', 50],
            [49, '&', 51],
            [52, '=', 54],
            [52, '|', 53],
            [55, '=', 56],
            [62, '|', 70],
            [62, '?', 74],
            [62, '"', 73],
            [62, "'", 72],
            [62, '0', 75],
            [62, 't', 63],
            [62, 'n', 64],
            [62, 'r', 65],
            [62, 'f', 66],
            [62, 'e', 67],
            [62, 'a', 68],
            [62, 'b', 69],
            [62, 'v', 71],
            [62, '\\', 70],
        ]

        self.EF = {
            1:'id',
            2: 'nint',
            4: 'nfloat',
            5: '+',
            6: '+=',
            7: '++',
            8: '-',
            9: '-=',
            10: '->',
            11: '--',
            12: '*',
            13: '**',
            14: '*=',
            15: 'Comentario Renglon',
            18: '/',
            19: '/=',
            20: '%',
            21: '%=',
            22: '=',
            23: '==',
            24: '<',
            26: '<<',
            25: '<=',
            27: '<<=',
            28: '>',
            29: '>=',
            30: '>>',
            31: '>>=',
            34: 'Literal', 
            37: 'LiteralCadena', 
            38: ':',
            39: '!',
            40: '!=',
            41: '.',
            42: ';',
            43: '(',
            44: ')',
            45: '[',
            46: ']',
            47: '{',
            48: '}',
            49: '&',
            50: '&=',
            51: '&&',
            52: '|',
            53: 'OR',
            54: '|=',
            55: '^',
            56: '^=',
            57: '~',
            58: '$',
            59: '#', 
            60: '?',
            61: '_',      
            62: r'\\', 
            63: r'\t',        
            64: r'\n',
            65: r'\r',
            66: r'\f',
            67: r'\e',
            68: r'\a',
            69: r'\b',
            70: r'\\\\',
            71: r'\v',
            72: r'\'',
            73: r'\"',
            74: r'\?',
            75: r'\0',
            76: 'Comentario Bloque',
            77: ','
        }

    def reservada(self, lexema):
        if lexema in self.reservadas:
            return self.reservadas[lexema]
        else:
            if lexema not in self.simbolos:
                self.simbolos.append(lexema)
            return "id." + lexema

    def categoria(self, caracter):
        if self.EA == 15:
            if caracter == "\n":
                return "FIN_COMENTARIO_LINEA"
            else:
                return "Alfabeto"

        if self.EA in [16, 17]:  
            if caracter == '*':
                return '*'
            elif caracter == '/':
                return '/'
            elif caracter == "\n":
                self.linea += 1
                return "Alfabeto"
            else:
                return "Alfabeto"

        if self.EA in [35, 36]:
            if caracter == '"':
                return '"'
            else:
                return "Alfabeto"
        
        if self.EA in [32, 33]:
            if caracter == "'":
                return "'"
            else:
                return "Alfabeto"
                            
        if self.Letra.match(caracter):
            return "Letra"
        elif self.Digito.match(caracter):
            return "Digito"
        elif caracter in ['+', '-', '/', '*', '%', '=', '<', '>', '!', '&', '|', 
                         '(', ')', '[', ']', '{', '}', ';', '?', '.', ':', ',', 
                         '"', "'", '^', '~', '$', '#', '_', '\\']:
            return caracter
        elif caracter in [' ', '\t', '\r']:
            return "Espacio"
        else:
            return "Error"
    
    def procesar(self, cadena):
        self.EA = self.EI
        lexema = ""
        self.inicioComentario = None
        lineatoken = self.linea

        i = 0
        while i < len(cadena):
            caracter = cadena[i]
            
            if self.EA == self.EI and caracter.strip() != "":
                lineatoken = self.linea

            if caracter == "\n" and self.EA not in [16, 17, 15]:
                self.linea += 1
                i += 1
                continue

            tipo = self.categoria(caracter)
            
            if tipo == "Espacio" and self.EA == self.EI:
                i += 1
                continue
                
            if tipo == "Error":
                self.errores.append([self.linea, caracter])
                i += 1
                continue
            
            if tipo == "FIN_COMENTARIO_LINEA":
                if self.EA == 15 and self.EA in self.EF:
                    self.EA = self.EI
                    lexema = ""
                    self.linea += 1
                    i += 1
                    continue
                    
            transicion = None
            for (estado, simbolo, destino) in self.TablaT:
                if estado == self.EA and (simbolo == tipo or simbolo == caracter):
                    transicion = destino
                    break

            if transicion is not None:
                if self.EA == 18 and caracter == '*':
                    self.inicioComentario = lineatoken
                lexema += caracter
                self.EA = transicion
                i += 1
            else:
                if self.EA in self.EF:
                    token = self.EF[self.EA]
                    if token == "id":
                        token = self.reservada(lexema)
                    
                    if token not in ["Comentario Renglon", "Comentario Bloque"]:
                        self.TiraTokens.append([lineatoken, lexema, token])

                    self.EA = self.EI
                    lexema = ""
                else:
                    if lexema:
                        self.errores.append([self.linea, lexema])
                    self.EA = self.EI
                    lexema = ""
                    i += 1
                                        
        if lexema and self.EA in self.EF:
            token = self.EF[self.EA]
            if token == "id":
                token = self.reservada(lexema)
            if token not in ["Comentario Renglon", "Comentario Bloque"]:
                self.TiraTokens.append([lineatoken, lexema, token])

    def analizar(self, entrada):
        self.procesar(entrada)
        return self.TiraTokens, self.errores