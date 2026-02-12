import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from Capa_de_persistencia.Analizador_Lexico.LexicoAFD import Analizador
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoTablaLR import AlgoritmoTablaLR

class AlgoritmoSemanticoFinal:
  
    def __init__(self):
        # Componentes del analizador
        self.lexico = Analizador()
        self.alg_TablaLR = AlgoritmoTablaLR()
        
        # Estructuras de datos principales
        self.pila = [0]  # Pila LR: alterna estados y símbolos
        self.pila_valores = {}  # Almacena valores de atributos (lexemas y traducciones)
        self.acciones_semanticas = {}  # Mapeo: producción -> acción semántica
        self.contador_simbolos = {}  # Contador para numerar símbolos no-terminales
        
        # Resultados del análisis
        self.codigo_python = []  # Código Python generado (lista de líneas)
        self.tokens = []  # Lista de tokens del programa fuente
        self.Listatokens = []  # Tokens con información completa (línea, lexema, tipo)
        self.camino = []  # Traza del análisis sintáctico
        self.esperados = []  # Tokens esperados en caso de error
        
        # Tabla LR y gramática
        self.tabla_lr = {}
        self.producciones_numeradas = []
        self.terminales = set()
        self.no_terminales = set()

    def cargar_gramatica_interna(self):
        ruta = Path(__file__).parent / "Final/gramaticaFinal.txt"
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                return [linea.strip() for linea in f if linea.strip()]
        except FileNotFoundError:
            return None

    def cargar_acciones_internas(self):
        ruta = Path(__file__).parent / "Final/accionesFinal.txt"
        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea or linea.startswith('#'):
                        continue
                    
                    if '{' in linea and '}' in linea:
                        # Separar producción de acción (última llave)
                        idx_abre = linea.rfind('{')
                        idx_cierra = linea.rfind('}')
                        
                        produccion = linea[:idx_abre].strip()
                        accion = linea[idx_abre+1:idx_cierra].strip()
                        
                        if '->' in produccion:
                            izq, der = produccion.split('->', 1)
                            # Normalizar espacios
                            clave = f"{izq.strip()} -> {' '.join(der.split())}"
                            self.acciones_semanticas[clave] = accion
            return True
        except FileNotFoundError:
            return False

    def buscar_accion_semantica(self, A, beta):
         #Busca la acción semántica para una producción A -> beta.
        
        beta_str = ' '.join(beta) if beta else 'ε'
        return self.acciones_semanticas.get(f"{A} -> {beta_str}")
    
    def obtener_numero_simbolo(self, simbolo):
        #Genera un número único para cada instancia de un símbolo.

        if simbolo not in self.contador_simbolos:
            self.contador_simbolos[simbolo] = 1
        else:
            self.contador_simbolos[simbolo] += 1
        return self.contador_simbolos[simbolo]

    def ejecutar_accion_recursiva(self, accion, simbolos_en_beta):
        #Ejecuta una acción semántica evaluando la expresión con ||.
        if not accion or ':=' not in accion:
            return ""
        
        _, lado_derecho = accion.split(':=', 1)
        elementos = [e.strip() for e in lado_derecho.strip().split('||')]
        
        resultado = []
        for elem in elementos:
            if elem.startswith('"') and elem.endswith('"'):
                # Literal de cadena
                texto = elem[1:-1].replace('\\n', '\n')
                resultado.append(texto)
            else:
                # Referencia a atributo
                valor = self.buscar_valor_en_beta(elem, simbolos_en_beta)
                if valor is not None:
                    resultado.append(str(valor))
        
        return ''.join(resultado)

    def buscar_valor_en_beta(self, variable, simbolos_en_beta):
        """
        Busca el valor de un atributo en los símbolos de la producción.
    
        Casos:
        - id.valex, nint.valex, etc -> busca el lexema del token
        - C1.trad, W2.trad, etc -> busca el valor del atributo del símbolo numerado
        """
        # Tokens con lexema
        if variable in ['id.valex', 'nint.valex', 'nfloat.valex', 'LiteralCadena.valex', 'Literal.valex']:
            token_name = variable.split('.')[0]
            for sim in simbolos_en_beta:
                if str(sim).startswith(f'{token_name}@'):
                    return self.pila_valores.get(str(sim), "")
            return ""
        
        # No-terminales con atributos
        if '.' in variable:
            base, _ = variable.split('.', 1)
            
            # Con subíndice (C1, C2, etc)
            if base and base[-1].isdigit():
                base_sin_num = base[:-1]
                subindice = int(base[-1])
                simbolos_tipo = [s for s in simbolos_en_beta if str(s).startswith(f"{base_sin_num}.")]
                indice = subindice - 1 if subindice > 0 else 0
                
                if indice < len(simbolos_tipo):
                    return self.pila_valores.get(simbolos_tipo[indice], "")
            
            # Sin subíndice (buscar el más reciente)
            for sim in reversed(simbolos_en_beta):
                if '.' in str(sim) and str(sim).split('.')[0] == base:
                    val = self.pila_valores.get(str(sim))
                    if val is not None:
                        return val
        
        return ""

    def procesar_codigo_final(self, codigo_generado):
        #Divide el código generado en líneas y lo almacena
        if codigo_generado:
            self.codigo_python.extend([l for l in codigo_generado.split('\n') if l.strip()])

    def formato_pila(self):
       #"Formatea la pila para mostrar en la traza del análisis
        resultado = []
        for item in self.pila:
            if isinstance(item, int):
                resultado.append(str(item))
            elif isinstance(item, tuple):
                tok, pos = item
                lexema = self.pila_valores.get(f"{tok}@{pos}", "")
                resultado.append(f'{tok}."{lexema}"' if lexema else tok)
            elif isinstance(item, str):
                resultado.append(item)
        return resultado

    def formato_entrada(self, postoken):
        #Formatea la entrada restante para mostrar en la traza
        resultado = []
        for i in range(postoken, len(self.tokens)):
            token = self.tokens[i]
            if token == '$':
                resultado.append('$')
            elif i < len(self.Listatokens):
                lexema = self.Listatokens[i][1]
                if token in ['id', 'nint', 'nfloat', 'LiteralCadena', 'Literal']:
                    resultado.append(f'{token}."{lexema}"')
                else:
                    resultado.append(token)
            else:
                resultado.append(token)
        return resultado

    def Algoritmo(self, postoken=0):
        #Algoritmo de análisis LR con backtracking.
        #Procesa tokens y ejecuta acciones semánticas al reducir.

        estado = self.pila[-1]
        token = self.tokens[postoken]
        
        accion_lista = self.tabla_lr.get(estado, {}).get(token, [])

        # Error: no hay acción para este token en este estado
        if not accion_lista:
            for t, acciones in self.tabla_lr.get(estado, {}).items():
                if acciones and t not in self.no_terminales:
                    self.esperados.append(t)

            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.formato_entrada(postoken),
                "accion": f"Error de sintaxis: se esperaba: {self.esperados}"
            })
            return False
        
        # Probar cada acción posible (backtracking)
        for accion in accion_lista:
            snapshot = (self.pila.copy(), self.pila_valores.copy(), 
                       self.contador_simbolos.copy(), postoken)

            resultado, npostoken = self.prueba_regresa(accion, postoken)

            if resultado == "aceptar":
                return True
            elif resultado == "continuar":
                if self.Algoritmo(npostoken):
                    return True
                # Restaurar estado
                self.pila, self.pila_valores, self.contador_simbolos, postoken = snapshot
        
        return False

    def prueba_regresa(self, accion, postoken):
        #Ejecuta una acción de la tabla LR (shift, reduce, accept).
        token = self.tokens[postoken]

        # SHIFT: desplazar token
        if accion.startswith('d'):
            nuevo_estado = int(accion[1:])

            # Guardar lexema de tokens
            if token in ['nint', 'nfloat', 'id', 'LiteralCadena', 'Literal']:
                if postoken < len(self.Listatokens):
                    lexema = self.Listatokens[postoken][1]
                    self.pila_valores[f"{token}@{postoken}"] = lexema

            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.formato_entrada(postoken),
                "accion": f'd{nuevo_estado}'
            })

            self.pila.extend([(token, postoken), nuevo_estado])
            return "continuar", postoken + 1

        # REDUCE: reducir por producción
        elif accion.startswith('r'):
            num_prod = int(accion[1:])
            A, beta = self.producciones_numeradas[num_prod - 1]

            # Extraer símbolos de la pila
            simbolos_en_beta = []
            if beta:
                temp_pila = self.pila[-(len(beta)*2):]
                for i in range(0, len(temp_pila), 2):
                    item = temp_pila[i]
                    if isinstance(item, tuple):
                        tok, pos = item
                        simbolos_en_beta.append(f"{tok}@{pos}")
                    else:
                        simbolos_en_beta.append(item)
            
            # Ejecutar acción semántica
            codigo_generado = ""
            accion_sem = self.buscar_accion_semantica(A, beta)
            if accion_sem:
                codigo_generado = self.ejecutar_accion_recursiva(accion_sem, simbolos_en_beta)
            
            # Guardar resultado con número único
            numero = self.obtener_numero_simbolo(A)
            simbolo_numerado = f"{A}.{numero}"
            self.pila_valores[simbolo_numerado] = codigo_generado
            
            # Si es la producción inicial, guardar código final
            if A == 'P' and codigo_generado.strip():
                self.procesar_codigo_final(codigo_generado)
            
            # Registrar en traza
            beta_str = ' '.join(beta) if beta else 'ε'
            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.formato_entrada(postoken),
                "accion": [f"r{num_prod} {A}→{beta_str}", f"{{{accion_sem}}}"] if accion_sem else f"r{num_prod} {A}→{beta_str}"
            })

            # Quitar símbolos de la pila
            if beta:
                for _ in range(len(beta) * 2):
                    self.pila.pop()

            # GOTO
            j = self.pila[-1] if self.pila else 0
            s_lista = self.tabla_lr.get(j, {}).get(A, [])
            if not s_lista:
                return "error", postoken
            
            self.pila.extend([simbolo_numerado, int(s_lista[0])])
            return "continuar", postoken

        # ACCEPT: análisis exitoso
        elif accion == 'aceptar':
            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.formato_entrada(postoken),
                "accion": 'Aceptar\n'
            })
            return "aceptar", postoken
        
        return "error", postoken

    def extraer_solo_tokens(self):
        #Extrae solo los nombres de tokens desde Listatokens
        for item in self.Listatokens:
            token = item[2]
            self.tokens.append('id' if token.startswith('id.') else token)
        
        if '$' not in self.tokens:
            self.tokens.append('$')

    def analizar(self, fuente):
        #Método principal: analiza el código fuente y genera código Python.

        # Cargar gramática y acciones
        gramatica = self.cargar_gramatica_interna()
        if not gramatica or not self.cargar_acciones_internas():
            return None

        # Análisis léxico
        self.Listatokens, errores = self.lexico.analizar(fuente)
        self.extraer_solo_tokens()

        # Construir tabla LR
        self.tabla_lr, self.terminales, self.no_terminales, self.producciones_numeradas = \
            self.alg_TablaLR.analizar(gramatica)

        # Reiniciar estructuras
        self.pila = [0]
        self.pila_valores = {}
        self.contador_simbolos = {}
        self.camino = []
        self.codigo_python = []

        # Análisis sintáctico-semántico
        self.Algoritmo()
        
        codigo_final = '\n'.join(self.codigo_python)
        
        return (
            self.camino,              # Traza del análisis
            self.Listatokens,         # Tokens identificados
            errores,                  # Errores léxicos
            self.tabla_lr,            # Tabla de análisis LR
            self.terminales,          # Símbolos terminales
            self.no_terminales,       # Símbolos no-terminales
            self.producciones_numeradas,  # Producciones de la gramática
            codigo_final              # Código Python generado
        )