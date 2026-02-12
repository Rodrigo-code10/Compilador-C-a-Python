import sys
from pathlib import Path
import io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sys.path.insert(0,str(Path(__file__).parent.parent.parent))
from Capa_de_persistencia.Analizador_Lexico.LexicoAFD import Analizador
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoTablaLR import AlgoritmoTablaLR

EPSILON = "\u03B5"
"""
Funcion nueva:
    accion.startswith('d'),  nos regresa True o False

    accion="dormir"
    print(accion.startswith('d'))
    -- Salida:True

    accion_2 = "bailar"
    print(accion_2.startswith('d'))
    -- Salida: False
"""

class AlgoritmoAnalizarSintactico:
    def __init__(self):
        self.lexico=Analizador()
        self.alg_TablaLR=AlgoritmoTablaLR()
        self.pila=[]
        self.tabla_lr={}
        self.producciones_numeradas=[]
        self.Listatokens=[]
        self.tokens=[]        
        self.camino=[]
        self.esperados=[]
        self.pila.append(0)

    def Algoritmo(self,postoken=0):
        estado=self.pila[-1]
        token=self.tokens[postoken]
        
        accion_lista=self.tabla_lr.get(estado, {}).get(token, [])

        if not accion_lista:
            acciones_del_estado=self.tabla_lr.get(estado, {})

            for t, acciones in acciones_del_estado.items():
                if acciones:
                    if t not in self.no_terminales:
                        self.esperados.append(t)

            self.camino.append({
                "pila": self.pila.copy(),
                "token": self.tokens[postoken:].copy(),
                "accion": f"Error de sintaxis: se esperaba: {self.esperados}"})
            return "error",postoken
                  
        for accion in accion_lista: #Multiples Acciones
            antes_pila=self.pila.copy()     #Copias del actual
            antes_camino=self.camino.copy()
            antes_postoken=postoken

            # Intentar esta acción
            resultado,npostoken=self.prueba_regresa(accion, postoken)

            if resultado == "aceptar":
                return True 
            elif resultado == "continuar":
                exito=self.Algoritmo(npostoken)
                if exito:
                    return True
                self.pila=antes_pila
                #self.camino=antes_camino
                postoken=antes_postoken
            else:   #Si la cago
                self.pila=antes_pila
                #self.camino=antes_camino
                postoken=antes_postoken
        return False   #Nada funciono


    def prueba_regresa(self, accion, postoken):
        #estado=self.pila[-1]
        token=self.tokens[postoken]

        #Desplazar j
        if accion.startswith('d'):
            nuevo_estado=int(accion[1:])

            self.camino.append({"pila":self.pila.copy(),
                                "token":self.tokens[postoken:].copy(),
                                "accion":'d'+ str(nuevo_estado)}) #Trazo

            self.pila.append(token)
            self.pila.append(nuevo_estado)
            postoken+=1
            return "continuar",postoken

        # Reducir
        elif accion.startswith('r'):
            num_prod=int(accion[1:])
            antes=num_prod
            A, beta=self.producciones_numeradas[num_prod-1]

            self.camino.append({"pila":self.pila.copy(),
                                "token":self.tokens[postoken:].copy(),
                                "accion":['r' + str(antes),f"{A} -> {' '.join(beta) if beta else 'ε' } "] }) #Trazo (EPSILON)

            if beta:  # Si beta tiene elementos
                for _ in range(len(beta)*2):
                    self.pila.pop()

            j=self.pila[-1]
            s_lista=self.tabla_lr.get(j, {}).get(A, [])
            if not s_lista:
                self.camino.append({
                    "pila": self.pila.copy(),
                    "token": self.tokens[postoken:].copy(),
                    "accion": f"Error de sintaxis: se esperaba {self.esperados}"})
                return "error",postoken
            s=int(s_lista[0])

            self.pila.append(A)
            self.pila.append(s)
            return "continuar",postoken

        # Aceptar
        elif accion=='aceptar':
            self.camino.append({"pila":self.pila.copy(),
                                "token":self.tokens[postoken:].copy(),
                                "accion":'Aceptar'}) #Trazo
            return "aceptar",postoken      

        # Error
        return "error",postoken

    def extraer_solo_tokens(self):
        for item in self.Listatokens:
            token=item[2] 
            if token.startswith('id.'):
                self.tokens.append('id')
            else:
                self.tokens.append(token)
 
        if '$' not in self.tokens:
            self.tokens.append('$')
        return self.tokens
    
    def analizar(self,gramatica,fuente):
        self.Listatokens,self.errores=self.lexico.analizar(fuente)
        self.extraer_solo_tokens()

        self.tabla_lr,self.terminales, self.no_terminales,self.producciones_numeradas=self.alg_TablaLR.analizar(gramatica)

        self.Algoritmo()
        
        print(f"Tokens: {self.tokens}")
        print(f"\nLista Tokens: {self.Listatokens}")

        """ DEBUG
        for i, (A, beta) in enumerate(self.producciones_numeradas, 1):
            print(f"{i}: {A} -> {' '.join(beta) if beta else 'ε'}")
        
        print("\n")
        for item in self.camino:
            print(item)
        """
        
        return self.camino,self.Listatokens,self.errores, self.tabla_lr,self.terminales, self.no_terminales,self.producciones_numeradas