import sys
from pathlib import Path
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from Capa_de_persistencia.Analizador_Lexico.LexicoAFD import Analizador
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoTablaLR import AlgoritmoTablaLR

EPSILON = "\u03B5"

class AlgoritmoSemantico:
    def __init__(self):
        self.lexico = Analizador()
        self.alg_TablaLR = AlgoritmoTablaLR()
        self.pila = []
        self.pila_valores = {} 
        self.tabla_lr = {}
        self.producciones_numeradas = []
        self.Listatokens = []
        self.tokens = []
        self.camino = []
        self.esperados = []
        self.acciones_semanticas = {}
        self.contador_simbolos = {}
        self.resultado_final = None
        self.pila.append(0)

    def cargar_acciones_semanticas(self, archivo_acciones):
        #Carga las acciones semánticas desde un archivo
        try:
            with open(archivo_acciones, 'r', encoding='utf-8') as f:
                lineas = f.readlines()
            
            for linea in lineas:
                linea = linea.strip()
                if not linea or linea.startswith('#'):
                    continue
                
                if '{' in linea and '}' in linea:
                    partes = linea.split('{')
                    produccion = partes[0].strip()
                    accion = partes[1].replace('}', '').strip()
                    
                    if '->' in produccion:
                        izq, der = produccion.split('->')
                        izq = izq.strip()
                        der = [s.strip() for s in der.split()]
                        
                        clave = f"{izq} -> {' '.join(der)}"
                        self.acciones_semanticas[clave] = accion
            
            return True
        except Exception as e:
            return False

    def buscar_accion_semantica(self, A, beta):
        #Busca la acción semántica para una producción
        beta_str = ' '.join(beta) if beta else 'ε'
        clave = f"{A} -> {beta_str}"
        return self.acciones_semanticas.get(clave, None)

    def obtener_numero_simbolo(self, simbolo):
        #Obtiene el número secuencial para un símbolo
        if simbolo not in self.contador_simbolos:
            self.contador_simbolos[simbolo] = 1
        else:
            self.contador_simbolos[simbolo] += 1
        return self.contador_simbolos[simbolo]

    def obtener_valor_de_pila(self, simbolo_numerado):
        #Obtiene el valor de un símbolo desde la pila de valores
        return self.pila_valores.get(simbolo_numerado, None)

    def evaluar_accion(self, accion, simbolos_en_beta):
        #Evalúa la acción semántica y retorna el valor calculado o traducido
        #simbolos_en_beta: lista de símbolos con sus números [E.1, +, T.2]

        accion_lower = accion.lower()
        
        # EXPRESIONES ARITMÉTICAS (GRAMÁTICA E) 
        if 'val' in accion_lower:
            # F -> nint {F.val = nint.valor}
            if 'nint' in accion_lower and 'valor' in accion_lower:
                for sim in simbolos_en_beta:
                    if sim in self.pila_valores:
                        valor = self.pila_valores[sim]
                        if isinstance(valor, (int, float)):
                            return valor, str(valor)
                return None, "?"
            
            # F -> id {F.val = id.lexema}
            elif 'id' in accion_lower and 'lexema' in accion_lower:
                for sim in simbolos_en_beta:
                    if sim in self.pila_valores:
                        valor = self.pila_valores[sim]
                        if isinstance(valor, str):
                            return valor, valor
                return None, "?"
            
            # T -> T * F {T.val = T1.val * F.val}
            elif '*' in simbolos_en_beta:
                val_t = None
                val_f = None
                for sim in simbolos_en_beta:
                    if sim.startswith('T.') and val_t is None:
                        val_t = self.obtener_valor_de_pila(sim)
                    elif sim.startswith('F.'):
                        val_f = self.obtener_valor_de_pila(sim)
                
                if val_t is not None and val_f is not None:
                    if isinstance(val_t, (int, float)) and isinstance(val_f, (int, float)):
                        resultado = val_t * val_f
                        return resultado, f"{val_t}*{val_f}={resultado}"
                    else:
                        resultado = f"{val_t}*{val_f}"
                        return resultado, resultado
                return None, "?"
            
            # T -> T / F
            elif '/' in simbolos_en_beta:
                val_t = None
                val_f = None
                for sim in simbolos_en_beta:
                    if sim.startswith('T.') and val_t is None:
                        val_t = self.obtener_valor_de_pila(sim)
                    elif sim.startswith('F.'):
                        val_f = self.obtener_valor_de_pila(sim)
                
                if val_t is not None and val_f is not None and val_f != 0:
                    resultado = val_t / val_f
                    return resultado, f"{val_t}/{val_f}={resultado}"
                return None, "?"
            
            # E -> E + T {E.val = E1.val + T.val}
            elif '+' in simbolos_en_beta:
                val_e = None
                val_t = None
                for sim in simbolos_en_beta:
                    if sim.startswith('E.') and val_e is None:
                        val_e = self.obtener_valor_de_pila(sim)
                    elif sim.startswith('T.'):
                        val_t = self.obtener_valor_de_pila(sim)
                
                if val_e is not None and val_t is not None:
                    if isinstance(val_e, (int, float)) and isinstance(val_t, (int, float)):
                        resultado = val_e + val_t
                        return resultado, f"{val_e}+{val_t}={resultado}"
                    else:
                        resultado = f"{val_e}+{val_t}"
                        return resultado, resultado
                return None, "?"
            
            # E -> E - T
            elif '-' in simbolos_en_beta:
                val_e = None
                val_t = None
                for sim in simbolos_en_beta:
                    if sim.startswith('E.') and val_e is None:
                        val_e = self.obtener_valor_de_pila(sim)
                    elif sim.startswith('T.'):
                        val_t = self.obtener_valor_de_pila(sim)
                
                if val_e is not None and val_t is not None:
                    resultado = val_e - val_t
                    return resultado, f"{val_e}-{val_t}={resultado}"
                return None, "?"
            
            # E -> T {E.val = T.val}
            elif len(simbolos_en_beta) == 1 and simbolos_en_beta[0].startswith('T.'):
                val = self.obtener_valor_de_pila(simbolos_en_beta[0])
                return val, str(val) if val is not None else "?"
            
            # T -> F {T.val = F.val}
            elif len(simbolos_en_beta) == 1 and simbolos_en_beta[0].startswith('F.'):
                val = self.obtener_valor_de_pila(simbolos_en_beta[0])
                return val, str(val) if val is not None else "?"
            
            # F -> ( E ) {F.val = E.val}
            elif '(' in simbolos_en_beta and ')' in simbolos_en_beta:
                for sim in simbolos_en_beta:
                    if sim.startswith('E.'):
                        val = self.obtener_valor_de_pila(sim)
                        return val, str(val) if val is not None else "?"
                return None, "?"
            
            # Si no coincide con ninguna regla de val
            return None, "?"
        
        # GRAMÁTICA S: ARREGLOS 
        # T -> int/char/float {T.tipo = "tipo"}
        elif 'tipo' in accion_lower and '=' in accion and '"' in accion:
            if '"int"' in accion:
                return "int", "int"
            elif '"char"' in accion:
                return "char", "char"
            elif '"float"' in accion:
                return "float", "float"
        
        # H -> ε {H.dimensiones = []}
        elif 'dimensiones' in accion_lower and '[]' in accion:
            return [], "[]"
        
        # H -> [ nint ] H {H.dimensiones = [nint.valor] + H1.dimensiones}
        elif 'dimensiones' in accion_lower and 'nint.valor' in accion_lower and '+' in accion_lower:
            valor_nint = None
            for sim in simbolos_en_beta:
                if sim == 'nint':
                    valor_nint = self.obtener_valor_de_pila(sim)
                    break
            
            dims_h1 = []
            for sim in simbolos_en_beta:
                if sim.startswith('H.'):
                    val = self.obtener_valor_de_pila(sim)
                    if isinstance(val, list):
                        dims_h1 = val
                        break
            
            if valor_nint is not None:
                resultado = [valor_nint] + dims_h1
                return resultado, str(resultado)
            
            return dims_h1 if dims_h1 else [], str(dims_h1) if dims_h1 else "[]"
        
        # V -> id H {V.info = (id.lexema, H.dimensiones)}
        elif 'info' in accion_lower and 'id.lexema' in accion_lower and 'h.dimensiones' in accion_lower:
            lexema = None
            for sim in simbolos_en_beta:
                if sim == 'id':
                    lexema = self.obtener_valor_de_pila(sim)
                    break
            
            dimensiones = []
            for sim in simbolos_en_beta:
                if sim.startswith('H.'):
                    val = self.obtener_valor_de_pila(sim)
                    if isinstance(val, list):
                        dimensiones = val
                        break
            
            if lexema:
                resultado = (lexema, dimensiones)
                return resultado, f"({lexema}, {dimensiones})"
            return None, "?"
        
        # S -> T V ; {S.codigo = declarar_variable(T.tipo, V.info)}
        elif 'declarar_variable' in accion_lower and 't.tipo' in accion_lower and 'v.info' in accion_lower:
            tipo = None
            for sim in simbolos_en_beta:
                if sim.startswith('T.'):
                    tipo = self.obtener_valor_de_pila(sim)
                    break
            
            v_info = None
            for sim in simbolos_en_beta:
                if sim.startswith('V.'):
                    v_info = self.obtener_valor_de_pila(sim)
                    break
            
            if tipo and v_info and isinstance(v_info, tuple) and len(v_info) == 2:
                nombre, dimensiones = v_info
                
                if isinstance(dimensiones, list) and len(dimensiones) > 0:
                    if len(dimensiones) == 1:
                        if tipo == 'int':
                            traduccion = f"{nombre} = [0] * {dimensiones[0]}"
                        elif tipo == 'float':
                            traduccion = f"{nombre} = [0.0] * {dimensiones[0]}"
                        elif tipo == 'char':
                            traduccion = f"{nombre} = [''] * {dimensiones[0]}"
                        else:
                            traduccion = f"{nombre} = [None] * {dimensiones[0]}"
                        return traduccion, traduccion
                    
                    elif len(dimensiones) == 2:
                        if tipo == 'int':
                            traduccion = f"{nombre} = [[0]*{dimensiones[1]} for _ in range({dimensiones[0]})]"
                        elif tipo == 'float':
                            traduccion = f"{nombre} = [[0.0]*{dimensiones[1]} for _ in range({dimensiones[0]})]"
                        elif tipo == 'char':
                            traduccion = f"{nombre} = [[''] * {dimensiones[1]} for _ in range({dimensiones[0]})]"
                        else:
                            traduccion = f"{nombre} = [[None]*{dimensiones[1]} for _ in range({dimensiones[0]})]"
                        return traduccion, traduccion
            
            return None, "?"
        
        # GRAMÁTICA D 
        else:
            ids = []
            tipo = None
            dimensiones = []
            
            for sim in simbolos_en_beta:
                val = self.obtener_valor_de_pila(sim)
                if val:
                    if isinstance(val, str):
                        if val in ['int', 'float', 'char', 'bool', 'double']:
                            tipo = val
                        else:
                            ids.append(val)
                    elif isinstance(val, list):
                        if all(isinstance(v, int) for v in val):
                            dimensiones = val
                        else:
                            ids.extend(val)
                    elif isinstance(val, int):
                        dimensiones.append(val)
            
            # GRAMÁTICA D: Declaraciones simples
            if tipo and ids and not dimensiones:
                ids_str = ", ".join(ids)
                traduccion = f"# Variables: {ids_str} de tipo {tipo}"
                return traduccion, traduccion
            
            # Solo tipo
            elif tipo:
                return tipo, tipo
            
            # Solo ids
            elif ids:
                return ids, ", ".join(ids) if len(ids) > 1 else ids[0]
            
            # Solo dimensiones
            elif dimensiones:
                return dimensiones, str(dimensiones)
            
            # Acción genérica
            else:
                return accion, accion

    def Algoritmo(self, postoken=0):
        estado = self.pila[-1]
        token = self.tokens[postoken]
        
        accion_lista = self.tabla_lr.get(estado, {}).get(token, [])

        if not accion_lista:
            acciones_del_estado = self.tabla_lr.get(estado, {})
            for t, acciones in acciones_del_estado.items():
                if acciones and t not in self.no_terminales:
                    self.esperados.append(t)

            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.tokens[postoken:].copy(),
                "accion": f"Error de sintaxis: se esperaba: {self.esperados}"
            })
            return "error", postoken

        for accion in accion_lista:
            antes_pila = self.pila.copy()
            antes_valores = self.pila_valores.copy()
            antes_contador = self.contador_simbolos.copy()
            antes_postoken = postoken

            resultado, npostoken = self.prueba_regresa(accion, postoken)

            if resultado == "aceptar":
                return True 
            elif resultado == "continuar":
                exito = self.Algoritmo(npostoken)
                if exito:
                    return True
                self.pila = antes_pila
                self.pila_valores = antes_valores
                self.contador_simbolos = antes_contador
                postoken = antes_postoken
            else:
                self.pila = antes_pila
                self.pila_valores = antes_valores
                self.contador_simbolos = antes_contador
                postoken = antes_postoken
        return False


    def formato_pila(self):
        #Formatea la pila mostrando los valores calculados
        resultado = []
        for item in self.pila:
            if isinstance(item, int):
                resultado.append(str(item))
            elif isinstance(item, str):
                # Si es un símbolo numerado (E.1, T.2), mostrar con su valor
                if '.' in item and item[0].isupper():
                    # Obtener el símbolo base (E, T, F, D, S, etc.)
                    base = item.split('.')[0]
                    
                    # Solo mostrar valor final para símbolos iniciales de gramática
                    # E para expresiones, D para declaraciones, S para arreglos
                    if base in ['E', 'D', 'S']:
                        valor = self.obtener_valor_de_pila(item)
                        if valor is not None:
                            if isinstance(valor, (int, float)):
                                resultado.append(f'{base}.{valor}')
                            elif isinstance(valor, list):
                                # Para listas, mostrar concatenado
                                valor_str = " ".join(str(v) for v in valor)
                                resultado.append(f'{base}."{valor_str}"')
                            elif isinstance(valor, tuple):
                                # Para tuplas de S (nombre, dimensiones)
                                resultado.append(f'{base}.{valor}')
                            else:
                                # Para strings (el código generado)
                                resultado.append(f'{base}."{valor}"')
                        else:
                            resultado.append(item)
                    else:
                        # Para otros símbolos (T, F, L, V), mostrar normal
                        resultado.append(item)
                else:
                    resultado.append(item)
        return resultado

    def prueba_regresa(self, accion, postoken):
        token = self.tokens[postoken]

        # Desplazar
        if accion.startswith('d'):
            nuevo_estado = int(accion[1:])

            # Si es un número o identificador, guardarlo
            if token in ['nint', 'id'] or token.startswith('id'):
                if postoken < len(self.Listatokens):
                    lexema = self.Listatokens[postoken][1]
                    tipo_token = self.Listatokens[postoken][2]
                    
                    # Si es un número
                    if tipo_token == 'nint':
                        try:
                            valor = int(lexema)
                        except:
                            try:
                                valor = float(lexema)
                            except:
                                valor = lexema
                    # Si es un identificador
                    elif tipo_token.startswith('id') or token == 'id':
                        valor = lexema  # Guardar el nombre de la variable
                    else:
                        valor = lexema
                    
                    # Guardar con el token como clave temporal
                    self.pila_valores[token] = valor

            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.tokens[postoken:].copy(),
                "accion": 'd' + str(nuevo_estado)
            })

            self.pila.append(token)
            self.pila.append(nuevo_estado)
            postoken += 1
            return "continuar", postoken

        # Reducir
        elif accion.startswith('r'):
            num_prod = int(accion[1:])
            A, beta = self.producciones_numeradas[num_prod - 1]

            # Buscar acción semántica
            accion_sem = self.buscar_accion_semantica(A, beta)
            
            # Obtener símbolos de beta desde la pila
            simbolos_en_beta = []
            if beta:
                # Extraer los últimos len(beta)*2 elementos (símbolo + estado)
                temp_pila = self.pila[-(len(beta)*2):]
                for i in range(0, len(temp_pila), 2):
                    simbolos_en_beta.append(temp_pila[i])
            
            # Evaluar acción semántica
            valor_resultado = None
            texto_accion = ""
            if accion_sem:
                valor_resultado, texto_accion = self.evaluar_accion(accion_sem, simbolos_en_beta)
            
            # Obtener número para el símbolo
            numero = self.obtener_numero_simbolo(A)
            simbolo_numerado = f"{A}.{numero}"
            
            # Guardar valor calculado
            if valor_resultado is not None:
                self.pila_valores[simbolo_numerado] = valor_resultado
            
            # Formatear salida
            beta_str = ' '.join(beta) if beta else 'ε'
            salida_base = f"r{num_prod} {A}→{beta_str}"
            
            if accion_sem:
                salida_completa = [salida_base, f"{{{accion_sem}}}"]
            else:
                salida_completa = salida_base

            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.tokens[postoken:].copy(),
                "accion": salida_completa
            })

            # Desapilar
            if beta:
                for _ in range(len(beta) * 2):
                    if self.pila:
                        self.pila.pop()

            j = self.pila[-1] if self.pila else 0
            s_lista = self.tabla_lr.get(j, {}).get(A, [])
            if not s_lista:
                self.camino.append({
                    "pila": self.formato_pila(),
                    "token": self.tokens[postoken:].copy(),
                    "accion": f"Error de sintaxis"
                })
                return "error", postoken
            s = int(s_lista[0])

            # Apilar símbolo con número
            self.pila.append(simbolo_numerado)
            self.pila.append(s)
            return "continuar", postoken

        # Aceptar
        elif accion == 'aceptar':
            # Buscar resultado final
            if len(self.pila) >= 2:
                simbolo_final = self.pila[-2]
                valor_final = self.obtener_valor_de_pila(simbolo_final)
                
                if valor_final is not None:
                    if isinstance(valor_final, (int, float)):
                        resultado_texto = f"Aceptar\nResultado: {valor_final}"
                        self.resultado_final = valor_final
                    else:
                        resultado_texto = f"Aceptar\n{valor_final}"
                        self.resultado_final = valor_final
                else:
                    resultado_texto = f"Aceptar\n{simbolo_final}"
                    self.resultado_final = simbolo_final
            else:
                resultado_texto = "Aceptar"
                self.resultado_final = "Aceptado"

            self.camino.append({
                "pila": self.formato_pila(),
                "token": self.tokens[postoken:].copy(),
                "accion": resultado_texto
            })
            return "aceptar", postoken

        return "error", postoken

    def extraer_solo_tokens(self):
        for item in self.Listatokens:
            token = item[2]
            if token.startswith('id.'):
                self.tokens.append('id')
            else:
                self.tokens.append(token)
        if '$' not in self.tokens:
            self.tokens.append('$')
        return self.tokens
    
    def analizar(self, gramatica, fuente, archivo_acciones):
        #Realiza el análisis sintáctico-semántico completo
        if not self.cargar_acciones_semanticas(archivo_acciones):
            return None, None, None, None, None, None, None

        self.Listatokens, self.errores = self.lexico.analizar(fuente)
        self.extraer_solo_tokens()

        self.tabla_lr, self.terminales, self.no_terminales, self.producciones_numeradas = \
            self.alg_TablaLR.analizar(gramatica)

        self.pila = [0]
        self.pila_valores = {}
        self.contador_simbolos = {}
        self.camino = []

        self.Algoritmo()
        
        return (self.camino, self.Listatokens, self.errores, 
                self.tabla_lr, self.terminales, self.no_terminales, 
                self.producciones_numeradas)