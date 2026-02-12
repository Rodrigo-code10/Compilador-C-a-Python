from .AlgoritmoPrimeroSiguientes import AlgoritmoPrimeroSiguientes
from .AlgoritmoColeccionCanonica import AlgoritmoColeccionCanonica

EPSILON = "\u03B5"

class AlgoritmoTablaLR:
    def __init__(self):
        self.alg_primeros_siguientes = AlgoritmoPrimeroSiguientes()
        self.alg_coleccion = AlgoritmoColeccionCanonica()
        
        # Propiedades heredadas
        self.reglas = {}
        self.simbolo_inicial = None
        self.estados = []
        self.PRIMEROS = {}
        self.SIGUIENTES = {}
        self.tabla_lr = {}
        self.terminales = set()
        self.no_terminales = set()
        self.producciones_numeradas = []
        self.transiciones = {}
        
    def LeerCadena(self, archivo):
        self.alg_primeros_siguientes.LeerCadena(archivo)
        self.reglas = dict(self.alg_primeros_siguientes.reglas)
        self.simbolo_inicial = list(self.alg_primeros_siguientes.reglas.keys())[0]
        
        # Identificar terminales y no terminales
        todos_simbolos = set()
        self.no_terminales = set(self.alg_primeros_siguientes.reglas.keys())
        
        for izq, producciones in self.alg_primeros_siguientes.reglas.items():
            for prod in producciones:
                for simbolo in prod:
                    if simbolo and simbolo not in ['EPSILON', 'ε']:
                        todos_simbolos.add(simbolo)

        self.terminales = todos_simbolos - self.no_terminales
        self.terminales.add("$")
        
        # Numerar producciones (empezando desde 1)
        self.producciones_numeradas = []
        for izq, producciones in self.alg_primeros_siguientes.reglas.items():
            for prod in producciones:
                if not prod or prod == [] or (len(prod) == 1 and prod[0] in ['EPSILON', 'ε', '']):
                    self.producciones_numeradas.append((izq, []))
                else:
                    self.producciones_numeradas.append((izq, prod))
        
        self.no_terminales.add(self.simbolo_inicial + "'")
        self.reglas[self.simbolo_inicial + "'"] = [
            [self.simbolo_inicial + "'", "->", "·", self.simbolo_inicial]
        ]
        
        for izq, der in self.producciones_numeradas:
            if der:  # Producción normal
                produccion_lr = [izq, "->", "·"] + der
            else:  # Epsilon
                produccion_lr = [izq, "->", "·"]
            
            if izq not in self.reglas:
                self.reglas[izq] = []
            self.reglas[izq].append(produccion_lr)
    
    def Algoritmo_Primeros(self):
        self.alg_primeros_siguientes.Algoritmo_Primeros()
        self.PRIMEROS = dict(self.alg_primeros_siguientes.PRIMEROS)
        
        # Asegurar que epsilon esté en el formato correcto
        for nt in self.PRIMEROS:
            self.PRIMEROS[nt] = {
                EPSILON if s in ['EPSILON', 'ε'] else s 
                for s in self.PRIMEROS[nt]
            }
    
    def Algoritmo_Siguientes(self):
        self.alg_primeros_siguientes.Algoritmo_Siguientes()
        self.SIGUIENTES = dict(self.alg_primeros_siguientes.SIGUIENTES)
    
    def ColeccionCanonica(self):
   
        self.alg_coleccion.reglas = dict(self.reglas)
        self.alg_coleccion.simbolo_inicial = self.simbolo_inicial
        # Ejecutar la colección canónica
        self.alg_coleccion.ColeccionCanonica()
        self.estados = [estado[:] for estado in self.alg_coleccion.estados]
        self._extraer_transiciones()
    
    def _extraer_transiciones(self):

        self.transiciones = {}
        
        for indice_estado, estado_actual in enumerate(self.estados):
            simbolos_procesados = set()
            for regla in estado_actual:
                if "·" in regla:
                    pos = regla.index("·")
                    if pos + 1 < len(regla):
                        simbolo = regla[pos + 1]
                        
                        if simbolo in simbolos_procesados:
                            continue
                        simbolos_procesados.add(simbolo)
                        
                        # Calcular el estado destino usando Ir_a
                        nuevo_estado = self.Ir_a(estado_actual, simbolo)
                        
                        if nuevo_estado:
                            for idx, e in enumerate(self.estados):
                                if nuevo_estado == e:
                                    self.transiciones[(indice_estado, simbolo)] = idx
                                    break
    
    def Cerradura(self, items):
        cerradura = items.copy()
        cambio = True
        while cambio:
            cambio = False
            nuevos_items = []
            
            for item in cerradura:
                if "·" in item:
                    pos = item.index("·")
                    if pos + 1 < len(item):
                        simbolo = item[pos + 1]
                        if simbolo in self.reglas:
                            for prod in self.reglas[simbolo]:
                                if prod not in cerradura and prod not in nuevos_items:
                                    nuevos_items.append(prod)
            
            if nuevos_items:
                cerradura.extend(nuevos_items)
                cambio = True
        
        return cerradura
    
    def Ir_a(self, I, X):
        mover = []
        for item in I:
            if "·" in item:
                pos = item.index("·")
                if pos + 1 < len(item) and item[pos + 1] == X:
                    nuevo = item.copy()
                    nuevo[pos], nuevo[pos + 1] = nuevo[pos + 1], nuevo[pos]
                    mover.append(nuevo)
        
        return self.Cerradura(mover) if mover else []
    
    def ConstruirTablaLR(self):
        # Inicializar la tabla
        for i in range(len(self.estados)):
            self.tabla_lr[i] = {}
            # Solo terminales en ACCIÓN
            for terminal in self.terminales:
                self.tabla_lr[i][terminal] = []
            # Solo no terminales en Ir_a
            for nt in self.no_terminales:
                if not nt.endswith("'"):
                    self.tabla_lr[i][nt] = []
        
        # Regla 1 y 3: Desplazamientos e Ir_a
        for (estado_origen, simbolo), estado_destino in self.transiciones.items():
            if simbolo in self.terminales:
                # ACCIÓN: Desplazamiento para terminales
                self.tabla_lr[estado_origen][simbolo].append(f"d{estado_destino}")
            elif simbolo in self.no_terminales and not simbolo.endswith("'"):
                # Ir_a: SOLO EL NÚMERO para no terminales
                self.tabla_lr[estado_origen][simbolo].append(str(estado_destino))
        
        # Regla 2: Reducciones
        for i, estado in enumerate(self.estados):
            for item in estado:
                if "·" in item:
                    pos = item.index("·")
                    
                    # Verificar si es item completo (punto al final)
                    if pos == len(item) - 1:
                        nt = item[0]
                        
                        # Caso especial: Aceptación
                        if nt == self.simbolo_inicial + "'":
                            self.tabla_lr[i]["$"].append("aceptar")
                            continue
                        
                        try:
                            idx_flecha = item.index("->")
                            cuerpo = [s for s in item[idx_flecha + 1:] if s != "·"]
                        except:
                            cuerpo = []
                        
                        # Buscar el número de producción
                        num_prod = None
                        for idx, (izq, der) in enumerate(self.producciones_numeradas):
                            if izq == nt and der == cuerpo:
                                num_prod = idx + 1  # Numerar desde 1
                                break
                        
                        if num_prod is not None:
                            for terminal in self.SIGUIENTES.get(nt, set()):
                                if terminal in self.terminales:
                                    self.tabla_lr[i][terminal].append(f"r{num_prod}")
    
    def analizar(self, entrada):
        self.LeerCadena(entrada)
        self.Algoritmo_Primeros()
        self.Algoritmo_Siguientes()
        self.ColeccionCanonica()
        self.ConstruirTablaLR()

        """ DEBUG
        for i in self.producciones_numeradas:
            print(i)

        for item, i in self.tabla_lr.items():
            print(f"{item}: {i}")
        """
        return self.tabla_lr, self.terminales, self.no_terminales, self.producciones_numeradas