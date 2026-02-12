class AlgoritmoColeccionCanonica:
    def __init__(self):
        self.reglas={}
        self.simbolo_inicial=None
        self.estados=[]
        self.estados_orden=[]
        self.trazos=[]

    def LeerCadena(self, archivo):
        for linea in archivo:
            linea=linea.strip()
            if "->" in linea:
                izquierda,derecha=linea.split("->")
                izquierda=izquierda.strip()

                if self.simbolo_inicial is None:
                    self.simbolo_inicial=izquierda
                    self.reglas[self.simbolo_inicial+"'"]=[[self.simbolo_inicial+"'", "->", "·", self.simbolo_inicial, "$"]]

                partes=derecha.split("|")
                producciones=[]
                for prod in partes:
                    prod=prod.strip()
                    # Caso especial: EPSILON
                    if prod.upper() == "EPSILON" or prod == "ε":
                        produccion_completa=[izquierda, "->", "·"]
                    else:
                        simbolos=prod.split()
                        simbolos.insert(0,"·")
                        simbolos.insert(0,"->")
                        produccion_completa=[izquierda]+simbolos
                    
                    producciones.append(produccion_completa)

                if izquierda not in self.reglas:
                    self.reglas[izquierda]=[]

                self.reglas[izquierda].extend(producciones)

    def ColeccionCanonica(self):
        regla_inicial=self.reglas[self.simbolo_inicial+"'"][0]
        inicial=self.Cerradura([regla_inicial], estado_num=0, es_inicial=True)
        self.estados=[inicial]
        self.estados_orden=[0]
        transiciones_procesadas=set()

        cambio=True
        while cambio:
            cambio=False
            nuevos_estados=[]

            for indice_estado in range(len(self.estados)):
                estado_actual=self.estados[indice_estado]
                
                for regla in estado_actual:
                    if "·" in regla:
                        pos=regla.index("·")
                        if pos+1 < len(regla):
                            simbolo=regla[pos+1]

                            if simbolo == "$":
                                traza_acept=f"lr_a(I{indice_estado},$)=Aceptacion"
                                if traza_acept not in self.trazos:
                                    self.trazos.append(traza_acept)
                                continue

                            clave_transicion=(indice_estado, simbolo)
                            if clave_transicion in transiciones_procesadas:
                                continue
                            
                            transiciones_procesadas.add(clave_transicion)
                            nuevo_estado=self.Ir_a(estado_actual, simbolo)

                            if nuevo_estado:
                                indice_existente=None
                                for idx, e in enumerate(self.estados + nuevos_estados):
                                    if nuevo_estado == e:
                                        indice_existente=idx
                                        break
                                
                                if indice_existente is None:
                                    num_nuevo=len(self.estados)+len(nuevos_estados)
                                    self.registrar_traza(estado_actual, simbolo, indice_estado, num_nuevo, nuevo_estado, False)
                                    nuevos_estados.append(nuevo_estado)
                                    self.estados_orden.append(num_nuevo)
                                    cambio=True
                                else:
                                    self.registrar_traza(estado_actual, simbolo, indice_estado, indice_existente, nuevo_estado, True)
                                    self.estados_orden.append(indice_existente)

            self.estados.extend(nuevos_estados)

    def Cerradura(self, items, estado_num=None, es_inicial=False):
        cerradura=items.copy()

        if es_inicial:
            items_texto=",".join(["{{" + "".join(it) + "}}" for it in items])
            self.trazos.append(f"cerradura({items_texto})")

        cambio=True
        while cambio:
            cambio=False
            nuevos_items=[]

            for item in cerradura:
                if "·" in item:
                    pos=item.index("·")
                    if pos+1 < len(item):
                        simbolo=item[pos+1]
                        if simbolo in self.reglas:
                            for prod in self.reglas[simbolo]:
                                if prod not in cerradura and prod not in nuevos_items:
                                    nuevos_items.append(prod)
            if nuevos_items:
                cerradura.extend(nuevos_items)
                cambio=True

        if es_inicial:
            items_estado=["{{" + "".join(it) + "}}" for it in cerradura]
            estado_completo="[" + ",".join(items_estado) + "]"
            self.trazos.append(f"I{estado_num}={estado_completo}")

        return cerradura

    def Ir_a(self, I, X):
        mover=[]
        for item in I:
            if "·" in item:
                pos=item.index("·")
                if pos+1 < len(item) and item[pos+1] == X:
                    nuevo=item.copy()
                    nuevo[pos], nuevo[pos+1]=nuevo[pos+1], nuevo[pos]
                    mover.append(nuevo)

        return self.Cerradura(mover) if mover else []       #Uso del if ternario
    
    def registrar_traza(self, I, X, num_I, num_nuevo, resultado, es_duplicado):
        mover=[]
        for item in I:
            if "·" in item:
                pos=item.index("·")
                if pos+1 < len(item) and item[pos+1] == X:
                    nuevo = item.copy()
                    nuevo[pos], nuevo[pos+1]=nuevo[pos+1], nuevo[pos]
                    mover.append(nuevo)
        
        items=",".join(["{{" + "".join(it) + "}}" for it in mover])
        self.trazos.append(f"lr_a(I{num_I},{X})=cerradura({items})")

        items_estado=["{{" + "".join(it) + "}}" for it in resultado]
        estado_completo="[" + ",".join(items_estado) + "]" if len(items_estado) > 1 else items_estado[0]
        
        sufijo="(ya existe)" if es_duplicado else ""   #If ternario
        self.trazos.append(f" I{num_nuevo}={estado_completo}{sufijo}")

    def analizar(self, entrada):
        self.LeerCadena(entrada)
        self.ColeccionCanonica()
        return self.estados, self.trazos