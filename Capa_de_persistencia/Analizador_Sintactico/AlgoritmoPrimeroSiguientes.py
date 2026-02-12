EPSILON="\u03B5"
class AlgoritmoPrimeroSiguientes:
    def __init__(self):
  
        self.PRIMEROS={}
        self.SIGUIENTES={}
        self.reglas={}

    def LeerCadena(self,archivo):
        for linea in archivo:
            linea=linea.strip()
            if "->" in linea:
                izquierda, derecha=linea.split("->")    
                izquierda=izquierda.strip()

                producciones=[]
                partes=derecha.split("|")
                for prod in partes:
                    prod=prod.strip()        
                    simbolos=prod.split()     # convierte "B C" -> ['B', 'C']
                    producciones.append(simbolos)

                if izquierda not in self.reglas:
                    self.reglas[izquierda]=[]

                for simbolo in producciones:
                    self.reglas[izquierda].append(simbolo)

    def Algoritmo_Primeros(self):
        for nt in self.reglas:
            self.PRIMEROS[nt]=set()

        cambio=True
        while cambio:
            cambio=False
            for nt, producciones in self.reglas.items():  #Parametro-valor
                for subprod in producciones: 
                    for simbolo in subprod:
                        if simbolo not in self.reglas:  # terminal  (3)
                            if simbolo not in self.PRIMEROS[nt]:
                                self.PRIMEROS[nt].add(simbolo)
                                cambio=True
                            break
                        else:  # no terminal                    
                            antes=len(self.PRIMEROS[nt])
                            self.PRIMEROS[nt].update(self.PRIMEROS[simbolo]-{EPSILON})
                            if EPSILON in self.PRIMEROS[simbolo]:
                                continue
                            if len(self.PRIMEROS[nt])>antes:
                                cambio=True
                            break
                    else:
                        if EPSILON not in self.PRIMEROS[nt]:
                            self.PRIMEROS[nt].add(EPSILON)
                            cambio=True

    def Algoritmo_Siguientes(self): 
        for nt in self.reglas:
            self.SIGUIENTES[nt]=set()

        inicial=list(self.reglas.keys())[0]
        self.SIGUIENTES[inicial].add("$")                                                       #(1)

        cambio=True
        while cambio:
            cambio=False
            for nt, producciones in self.reglas.items():
                for subprod in producciones:
                    for i, simbolo in enumerate(subprod):
                        if simbolo in self.reglas:  #No terminal
                            beta=subprod[i+1:] 
                            if beta:
                                primero_beta=set()
                                for j in beta:
                                    if j in self.reglas:  # no terminal
                                        primero_beta.update(self.PRIMEROS[j]-{EPSILON})         #(2)
                                        if EPSILON in self.PRIMEROS[j]:
                                            continue
                                        else:
                                            break
                                    else:  # terminal
                                        primero_beta.add(j)
                                        break
                                else:
                                    primero_beta.add(EPSILON)

                                antes=len(self.SIGUIENTES[simbolo])
                                self.SIGUIENTES[simbolo].update(primero_beta-{EPSILON})
                                if len(self.SIGUIENTES[simbolo])>antes:
                                    cambio=True

                                if EPSILON in primero_beta:                                     #(3.2)
                                    antes=len(self.SIGUIENTES[simbolo])
                                    self.SIGUIENTES[simbolo].update(self.SIGUIENTES[nt])
                                    if len(self.SIGUIENTES[simbolo])>antes:
                                        cambio=True
                            else:
                                antes=len(self.SIGUIENTES[simbolo])                             #(3.1)
                                self.SIGUIENTES[simbolo].update(self.SIGUIENTES[nt])
                                if len(self.SIGUIENTES[simbolo])>antes:
                                    cambio=True                         

    def analizar(self,entrada):
        self.LeerCadena(entrada)
        self.Algoritmo_Primeros()
        self.Algoritmo_Siguientes()
        return self.PRIMEROS,self.SIGUIENTES