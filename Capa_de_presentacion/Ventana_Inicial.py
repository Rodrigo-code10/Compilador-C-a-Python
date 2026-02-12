import tkinter as tk
from PIL import Image, ImageTk
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).parent.parent))
from Capa_de_presentacion.Lexico.AnalizadorLexico import AnalizadorLexico
from Capa_de_presentacion.Sintactico.AnalizadorSintactico import AnalizadorSintactico
from Capa_de_presentacion.Semantico.AnalizadorSemantico import AnalizadorSemantico

# Definir colores
COLOR_FONDO="#F5F7FA"
COLOR_PANEL="#232D4D"
COLOR_HEADER="#0C2D57"
COLOR_BOTON="#0C2D57"
COLOR_BOTON_HOVER="#5475D4"
COLOR_TEXTO_BLANCO="#FFFFFF"
COLOR_ESTADO="#50E6EC"

class CompiladorInterfaz:
    def __init__(self,root):
        self.root=root
        self.root.title("Compilador")
        self.root.geometry("950x600")
        self.root.configure(bg=COLOR_FONDO)

        self.iconos=self.cargar_iconos()

        self.barra_superior()
        self.panel()
        self.crear_main()

    def cargar_iconos(self):
        path=Path(__file__).parent.parent / "Capa_de_persistencia" / "Imagenes"
    
        # Función auxiliar para cargar imágenes
        def cargar(nombre, tamaño):
            return ImageTk.PhotoImage( Image.open(path/nombre).resize(tamaño))
        
        return {
            "Lexico":cargar("lexico.png",(24,24)),
            "Sintactico":cargar("sintactico.png",(24,24)),
            "Salir":cargar("salir.png",(24,24)),
            "Abrir":cargar("Imagen_Abrir.png",(20,20)),
            "Analizar":cargar("Imagen_analizar.png",(20,20)),
            "Limpiar":cargar("Imagen_limpiar.png",(20,20)),
            "Regresar":cargar("Imagen_Regresar.png",(20,20)),
            "AFD":cargar("AFD.png",(50,50)),
            "Flex":cargar("Flex.png",(50,50)),
            "Primeros_Siguientes":cargar("Primeros_Siguientes.png",(50,50)),
            "Coleccion":cargar("Coleccion.png",(50,50)),
            "Tabla":cargar("Tabla.png",(50,50)),
            "AnalisisSinctactico":cargar("AnalisisSinctactico.png",(50,50)),
            "Panel":cargar("monkey.png",(190,190)),
            "AnalisisFinal":cargar("AnalizadorSintacticoFinal.png",(50,50)),
            "Semantico": cargar("semantico.png", (24, 24)),
            "Semantico2": cargar("semantico2.png", (50, 50)),
            "Flex-Bison": cargar("lexico.png",(50,50)), 
        }
    
    def barra_superior(self):    
        topbar=tk.Frame(self.root, bg=COLOR_HEADER, height=60)
        topbar.pack(side="top", fill="x")
        titulo=tk.Label(topbar, text="Compilador", 
                        bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO, 
                        font=("Montserrat", 22, "bold"), padx=30)
        titulo.pack(expand=True, anchor="center")

    def panel(self):            #Crea el panel izquierdo
        panel=tk.Frame(self.root, bg=COLOR_PANEL, width=270)
        panel.pack(side="left", fill="y")
        panel.pack_propagate(False)
        botones=[
            {"text": "Analizador lexico", "image": self.iconos["Lexico"], "command": self.iniciar_analizadorLexico},
            {"text": "Analizador sintáctico", "image": self.iconos["Sintactico"], "command": self.iniciar_analizadorSintactico},
            {"text": "Analizador semántico", "image": self.iconos["Semantico"], "command": self.iniciar_analizadorSemantico},
            {"text": "Salir", "image": self.iconos["Salir"], "command": self.salir}
        ]

        for boton in botones:
            b=tk.Button(panel, text=boton["text"],
                        image=boton["image"], compound="left",
                        bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 15), relief="flat",
                        bd=0, anchor="w", padx=20, pady=10, 
                        command=boton["command"])
            b.pack(fill="x", pady=(30, 0))
            b.bind("<Enter>",lambda e: self.on_enter)
            b.bind("<Leave>",lambda e: self.on_leave)

        logo=tk.Label(panel, image=self.iconos["Panel"], bg=COLOR_PANEL)
        logo.pack(pady=20)
            

    def crear_main(self):
        main=tk.Frame(self.root, bg=COLOR_FONDO)
        main.pack(side="left", fill="both", expand=True)

        bienvenida=tk.Label(main, text="Bienvenido al Compilador\nSelecciona una acción en el menú lateral.",
                            bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 18), justify="left")
        bienvenida.pack(padx=50, pady=60, anchor="nw")

    def salir(self):
        self.root.quit()

    def on_enter(e):
        e.widget.config(bg=COLOR_BOTON_HOVER)

    def on_leave(e):
        e.widget.config(bg=COLOR_BOTON)
    
    def iniciar_analizadorLexico(self):
        AnalizadorLexico(self.root,self.iconos)
    
    def iniciar_analizadorSintactico(self):
        AnalizadorSintactico(self.root,self.iconos)
    
    def iniciar_analizadorSemantico(self):
        AnalizadorSemantico(self.root, self.iconos)
