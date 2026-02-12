import tkinter as tk
from tkinter import filedialog, scrolledtext,messagebox
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).parent.parent))
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoPrimeroSiguientes import AlgoritmoPrimeroSiguientes
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoColeccionCanonica import AlgoritmoColeccionCanonica
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoAnalizarSintactico import AlgoritmoAnalizarSintactico
from Capa_de_persistencia.Analizador_Sintactico.AlgoritmoTablaLR import AlgoritmoTablaLR
from Capa_de_presentacion.Tablas import dibuja_tablas_PrimeroSiguientes
from Capa_de_presentacion.Tablas import dibuja_tablas_ColeccionCanonica
from Capa_de_presentacion.Tablas import dibuja_tabla_LR
from Capa_de_presentacion.Tablas import dibuja_tabla_Algortimo_Sintactico
from Capa_de_presentacion.Tablas import dibuja_resultados_completos

# Definir colores
COLOR_FONDO="#F5F7FA"
COLOR_PANEL="#232D4D"
COLOR_HEADER="#0C2D57"
COLOR_BOTON="#0C2D57"
COLOR_BOTON_HOVER="#5475D4"
COLOR_TEXTO_BLANCO="#FFFFFF"
COLOR_ESTADO="#50E6EC"

class Base: #Metodos usados en todas las pantallas
    def __init__(self,parent,iconos):
        self.parent=parent
        self.iconos=iconos
        self.root2=tk.Toplevel(parent)
        self.root2.title("Analizador Sintactico")
        self.root2.geometry("950x600")
        self.root2.configure(bg=COLOR_FONDO)

        self.encabezado()
        self.controles()
        self.area_texto()
        self.boton_regresar(self.root2,self.parent,self.iconos)

    def boton_regresar(self,actual,padre,iconos):   #Botón para regresar al principal 
        boton=tk.Button(self.root2, text=" Regresar", width=120,image=iconos["Regresar"],
                        compound="left", command=lambda: self.regresar(actual,padre),  # Cierra la ventana actual,vuelve al anterior
                        bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 11), relief="flat", bd=0)
        boton.pack(pady=10)
        boton.bind("<Enter>", self.on_enter)
        boton.bind("<Leave>", self.on_leave)
        return boton

    def regresar(self,actual,padre):
        actual.destroy()
        if padre:
            padre.deiconify()

    def on_enter(self, e):
        if e.widget["state"]!="disabled":
            e.widget.config(bg=COLOR_BOTON_HOVER)

    def on_leave(self, e):
        if e.widget["state"] != "disabled":
            e.widget.config(bg=COLOR_BOTON)

    def encabezado(self):
        encabezado=tk.Frame(self.root2, bg=COLOR_HEADER, height=50)
        encabezado.pack(side="top", fill="x")
        titulo=tk.Label(encabezado, text="🛠 Analizador Sintactico",
                        bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat",16,"bold"), anchor="w", padx=20)
        titulo.pack(side="left", fill="y")

    def controles(self):
        frame_controles=tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_controles.pack(padx=20, pady=15, fill="x")

        lbl_seleccione=tk.Label(frame_controles, text="Seleccione un programa fuente:",
                                bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_seleccione.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=8)

        self.entry_ruta=tk.Entry(frame_controles, width=50, state="readonly",
                                 font=("Consolas", 10),bg="#FFFFFF", 
                                 fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_ruta.grid(row=1, column=1, padx=5, pady=8, columnspan=2, sticky="ew")

        #Configurar botones
        boton_abrir=tk.Button(frame_controles, text=" Abrir", width=120,image=self.iconos["Abrir"],
                              compound="left", command=self.abrir_archivo,
                              bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO, font=("Montserrat", 10),
                              relief="flat", bd=0)
        boton_abrir.grid(row=0, column=1, padx=5, pady=8)
        boton_abrir.bind("<Enter>", self.on_enter)
        boton_abrir.bind("<Leave>", self.on_leave)

        frame_botones=tk.Frame(frame_controles, bg=COLOR_FONDO)
        frame_botones.grid(row=2, column=0, columnspan=3, pady=15)

        self.boton_analizar=tk.Button(frame_botones, text=" Analizar", width=120,image=self.iconos["Analizar"],
                                      compound="left", state="disabled", command=self.analizar,
                                      bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                      font=("Montserrat", 10), relief="flat", bd=0)
        self.boton_analizar.pack(side="left", padx=10)

        self.boton_limpiar=tk.Button(frame_botones, text=" Limpiar", width=120,image=self.iconos["Limpiar"],
                                     compound="left", state="disabled", command=self.limpiar,
                                     bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                     font=("Montserrat", 10), relief="flat", bd=0)
        self.boton_limpiar.pack(side="left", padx=10)

        #Configurar columnas
        frame_controles.grid_columnconfigure(1, weight=1)

    def area_texto(self):   #Área de texto
        self.area_texto=scrolledtext.ScrolledText(
                                self.root2, font=("Consolas", 12), wrap="word", 
                                height=12,bg="#FFFFFF", fg=COLOR_HEADER, 
                                relief="solid", bd=1,selectbackground=COLOR_BOTON_HOVER, 
                                selectforeground=COLOR_TEXTO_BLANCO)
        self.area_texto.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.area_texto.config(state="disabled")
    
    def abrir_archivo(self):
        file_path=filedialog.askopenfilename(parent=self.root2, title="Selecione un programa fuente",
                                             initialdir=Path(__file__).parent.parent / "Archivos_Pruebas", 
                                             filetypes=[("Todos", "*.txt *.py *.md"), ("Todos", "*.*")])
        if file_path:
            self.entry_ruta.config(state="normal")
            self.entry_ruta.delete(0, tk.END)
            self.entry_ruta.insert(0, file_path)
            self.entry_ruta.config(state="readonly")
            self.boton_analizar.config(state="normal", bg=COLOR_BOTON)
            self.mostrar_contenido(file_path)

    def mostrar_contenido(self, ruta):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido=f.read()
            self.area_texto.config(state="normal")
            self.area_texto.delete("1.0", tk.END)
            self.area_texto.insert(tk.END, contenido)
            self.area_texto.config(state="disabled")
        except Exception as e:
            self.area_texto.config(state="normal")
            self.area_texto.delete("1.0", tk.END)
            self.area_texto.insert(tk.END, f"Error al abrir archivo: {str(e)}")
            self.area_texto.config(state="disabled")

    def limpiar(self):
        self.entry_ruta.config(state="normal")
        self.entry_ruta.delete(0, tk.END)
        self.entry_ruta.config(state="readonly")
        self.area_texto.config(state="normal")
        self.area_texto.delete("1.0", tk.END)
        self.area_texto.config(state="disabled")
        self.boton_analizar.config(state="disabled", bg="#CCCCCC")
        self.boton_limpiar.config(state="disabled", bg="#CCCCCC")


class AnalizadorSintactico(Base):  # Nueva ventana para el analizador Sintáctico
    def __init__(self,root,iconos):
        self.iconos=iconos
        self.root2=tk.Toplevel(root)
        self.root2.title("Analizador Sintáctico")
        self.root2.geometry("950x600")
        self.root2.configure(bg=COLOR_FONDO)

        self.menu()
        self.boton_regresar(self.root2, None, self.iconos)

    def menu(self):
        frame_menu=tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_menu.pack(padx=30, pady=20, fill="x")
        lbl_seleccione=tk.Label(frame_menu, text="Seleccione la accion hacer:",
                                bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 18))
        lbl_seleccione.grid(row=0, column=0, sticky="w", padx=(0, 20), pady=8)

        opciones=[
            ("Algoritmo Primeros y Siguientes", self.iniciar_Primeros_Segundos, self.iconos.get("Primeros_Siguientes")),
            ("Algoritmo Colección Canonica", self.iniciar_Coleccion_Canonica, self.iconos.get("Coleccion")),
            ("Algoritmo de Tabla de análisis sintáctico LR", self.iniciar_Tabla_Analisis, self.iconos.get("Tabla")),
            ("Analizador Sintáctico", self.iniciar_Analizador_Sintactico, self.iconos.get("AnalisisSinctactico")),
            ("Analizador Sintáctico Proyecto Final", self.iniciar_Analizador_SintacticoFinal, self.iconos.get("AnalisisFinal"))
        ]

        for i,(texto, comando, icono) in enumerate(opciones):
            if i<2:  # fila 1
                row, col=1,i
                span=1
            elif i<4:  # fila 2
                row, col=2,i-2
                span=1
            else:  # último
                row, col=3,0
                span=2

            frame_opcion=tk.Frame(frame_menu, bg=COLOR_FONDO, relief="ridge", bd=1)
            frame_opcion.grid(row=row, column=col, columnspan=span,
                              padx=10, pady=10, sticky="nsew")

            boton=tk.Button(frame_opcion, text=texto,
                            image=icono, compound="top",
                            command=comando, bg=COLOR_BOTON,
                            fg=COLOR_TEXTO_BLANCO,
                            font=("Montserrat", 14),
                            relief="flat",
                            padx=10, pady=15)
            boton.pack(expand=False, fill="both")
            boton.bind("<Enter>", self.on_enter)
            boton.bind("<Leave>", self.on_leave)

        for i in range(2):
            frame_menu.grid_columnconfigure(i, weight=1, uniform="equal")
        
        for i in range(1, 4):
            frame_menu.grid_rowconfigure(i, weight=1)

    #Agregar más opciones depenmdiendo del menu
    def iniciar_Primeros_Segundos(self):
        self.root2.withdraw()
        AlgoritmoPrimeroSegundos(self.root2,self.iconos)

    def iniciar_Coleccion_Canonica(self):
        self.root2.withdraw()
        AlgoritmoColeccion_Canonica(self.root2,self.iconos)   

    def iniciar_Tabla_Analisis(self):
        self.root2.withdraw()
        AlgoritmoTabla_Analisis(self.root2,self.iconos) 

    def iniciar_Analizador_Sintactico(self):
        self.root2.withdraw()
        AlgoritmoAnalizador_Sintactico(self.root2,self.iconos)

    def iniciar_Analizador_SintacticoFinal(self):
        self.root2.withdraw()
        AlgoritmoAnalizador_SintacticoFinal(self.root2,self.iconos)


class AlgoritmoPrimeroSegundos(Base):
    def analizar(self):
        contenido=self.area_texto.get("1.0", tk.END).strip().splitlines()
        lex=AlgoritmoPrimeroSiguientes()
        primeros,siguientes=lex.analizar(contenido)

        dibuja_tablas_PrimeroSiguientes(self.root2, primeros, siguientes)

        self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

class AlgoritmoColeccion_Canonica(Base):
    def analizar(self):
        contenido=self.area_texto.get("1.0", tk.END).strip().splitlines()
        lex=AlgoritmoColeccionCanonica()
        trazos=lex.analizar(contenido)

        dibuja_tablas_ColeccionCanonica(self.root2,trazos) #"estados" para más tarde

        self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

class  AlgoritmoTabla_Analisis(Base):
    def analizar(self):
        contenido=self.area_texto.get("1.0", tk.END).strip().splitlines()
        lex=AlgoritmoTablaLR()
        tabla_lr, terminales, no_terminales, producciones = lex.analizar(contenido)

        dibuja_tabla_LR(self.root2, tabla_lr, terminales, no_terminales, producciones)

        self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)


class VentanaAnalizadorBase(Base):
    def __init__(self, parent, iconos, titulo="Analizador Base"):
        self.parent=parent
        self.iconos=iconos
        self.root2=tk.Toplevel(parent)
        self.root2.title(titulo)
        self.root2.geometry("1200x750")
        self.root2.configure(bg=COLOR_FONDO)

        self.contenido_programa=None
        self.contenido_gramatica=None

        self.encabezado()
        self.controles_dobles()
        self.area_texto_doble()
        self.boton_regresar(self.root2, self.parent, self.iconos)

    def encabezado(self):
        lbl = tk.Label(self.root2, text=self.root2.title(),
                       bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                       font=("Montserrat", 14, "bold"), pady=10)
        lbl.pack(fill="x")

    def controles_dobles(self):
        # Frame principal con dos columnas
        self.frame_controles = tk.Frame(self.root2, bg=COLOR_FONDO)
        self.frame_controles.pack(padx=20, pady=15, fill="x")

        # Configurar rejilla
        self.frame_controles.columnconfigure(0, weight=1)
        self.frame_controles.columnconfigure(1, weight=1)

        # COLUMNA IZQUIERDA: Programa fuente
        lbl_prog = tk.Label(self.frame_controles, text="Seleccione programa fuente:",
                            bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_prog.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=8)

        self.entry_prog = tk.Entry(self.frame_controles, width=40, state="readonly",
                                   font=("Consolas", 10), bg="#FFFFFF",
                                   fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_prog.grid(row=1, column=0, padx=5, pady=8, sticky="ew")

        boton_abrir_prog = tk.Button(self.frame_controles, text=" Abrir", width=120,
                                     image=self.iconos["Abrir"], compound="left",
                                     command=lambda: self.abrir_archivo_tipo("programa"),
                                     bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                                     font=("Montserrat", 10), relief="flat", bd=0)
        boton_abrir_prog.grid(row=0, column=0, sticky="e", padx=(0, 10))
        boton_abrir_prog.bind("<Enter>", self.on_enter)
        boton_abrir_prog.bind("<Leave>", self.on_leave)

        # COLUMNA DERECHA: Gramática
        lbl_gram = tk.Label(self.frame_controles, text="Seleccione gramática:",
                            bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_gram.grid(row=0, column=1, sticky="w", padx=(20, 10), pady=8)

        self.entry_gram = tk.Entry(self.frame_controles, width=40, state="readonly",
                                   font=("Consolas", 10), bg="#FFFFFF",
                                   fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_gram.grid(row=1, column=1, padx=5, pady=8, sticky="ew")

        boton_abrir_gram = tk.Button(self.frame_controles, text=" Abrir", width=120,
                                     image=self.iconos["Abrir"], compound="left",
                                     command=lambda: self.abrir_archivo_tipo("gramatica"),
                                     bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                                     font=("Montserrat", 10), relief="flat", bd=0)
        boton_abrir_gram.grid(row=0, column=1, sticky="e", padx=(0, 10))
        boton_abrir_gram.bind("<Enter>", self.on_enter)
        boton_abrir_gram.bind("<Leave>", self.on_leave)

        # BOTONES ABAJO
        frame_botones = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_botones.pack(pady=15)

        self.boton_analizar = tk.Button(frame_botones, text=" Analizar", width=120,
                                        image=self.iconos["Analizar"], compound="left",
                                        state="disabled", command=self.analizar,
                                        bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                        font=("Montserrat", 10), relief="flat", bd=0)
        self.boton_analizar.pack(side="left", padx=10)

        self.boton_limpiar = tk.Button(frame_botones, text=" Limpiar", width=120,
                                       image=self.iconos["Limpiar"], compound="left",
                                       state="disabled", command=self.limpiar,
                                       bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                       font=("Montserrat", 10), relief="flat", bd=0)
        self.boton_limpiar.pack(side="left", padx=10)

    def area_texto_doble(self):
        frame_paneles = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_paneles.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        frame_paneles.columnconfigure(0, weight=1)
        frame_paneles.columnconfigure(1, weight=1)
        frame_paneles.rowconfigure(0, weight=1)

        # Panel izquierdo - Programa fuente
        frame_izquierdo = tk.Frame(frame_paneles, bg=COLOR_FONDO)
        frame_izquierdo.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        lbl_programa = tk.Label(frame_izquierdo, text="PROGRAMA FUENTE",
                                bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                                font=("Montserrat", 12, "bold"), padx=10, pady=5)
        lbl_programa.pack(fill="x")

        self.area_programa = scrolledtext.ScrolledText(frame_izquierdo, font=("Consolas", 11),
                                                       wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                       relief="solid", bd=1)
        self.area_programa.pack(fill="both", expand=True)
        self.area_programa.config(state="disabled")

        # Panel derecho - Gramática
        frame_derecho = tk.Frame(frame_paneles, bg=COLOR_FONDO)
        frame_derecho.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        lbl_gramatica = tk.Label(frame_derecho, text="GRAMÁTICA",
                                 bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                                 font=("Montserrat", 12, "bold"), padx=10, pady=5)
        lbl_gramatica.pack(fill="x")

        self.area_gramatica = scrolledtext.ScrolledText(frame_derecho, font=("Consolas", 11),
                                                        wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                        relief="solid", bd=1)
        self.area_gramatica.pack(fill="both", expand=True)
        self.area_gramatica.config(state="disabled")

    def abrir_archivo_tipo(self, tipo):
        tipo = tipo.lower().strip()
        tipo_texto = "gramática" if tipo == "gramatica" else "programa fuente"

        if tipo == "gramatica":
            tipos_archivo = [("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        else:
            tipos_archivo = [("Archivos C", "*.c"), ("Todos los archivos", "*.*")]

        ruta = filedialog.askopenfilename(
            parent=self.root2,
            title=f"Seleccione {tipo_texto}",
            initialdir=Path(__file__).parent.parent / "Archivos_Pruebas",
            filetypes=tipos_archivo
        )
        if not ruta:
            return

        entry = self.entry_prog if tipo == "programa" else self.entry_gram
        entry.config(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, ruta)
        entry.config(state="readonly")

        self.mostrar_contenido_archivo(ruta, tipo)

        if self.entry_prog.get() and self.entry_gram.get():
            self.boton_analizar.config(state="normal", bg=COLOR_BOTON)
            self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

    def mostrar_contenido_archivo(self, ruta, tipo):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()

            area = self.area_programa if tipo == "programa" else self.area_gramatica
            area.config(state="normal")
            area.delete("1.0", tk.END)
            area.insert(tk.END, contenido)
            area.config(state="disabled")

            if tipo == "programa":
                self.contenido_programa = contenido.strip().splitlines()
            else:
                self.contenido_gramatica = contenido.strip().splitlines()

        except Exception as e:
            mensaje_error = f"Error al abrir archivo: {str(e)}"
            area = self.area_programa if tipo == "programa" else self.area_gramatica
            area.config(state="normal")
            area.delete("1.0", tk.END)
            area.insert(tk.END, mensaje_error)
            area.config(state="disabled")

    def limpiar(self):
        for entry in [self.entry_prog, self.entry_gram]:
            entry.config(state="normal")
            entry.delete(0, tk.END)
            entry.config(state="readonly")

        for area in [self.area_programa, self.area_gramatica]:
            area.config(state="normal")
            area.delete("1.0", tk.END)
            area.config(state="disabled")

        self.boton_analizar.config(state="disabled", bg="#CCCCCC")
        self.boton_limpiar.config(state="disabled", bg="#CCCCCC")

    def boton_regresar(self, root, parent, iconos):
        btn = tk.Button(root, text="Regresar", command=root.destroy,
                        bg="#D9534F", fg="white", font=("Montserrat", 10))
        btn.pack(pady=10)

class AlgoritmoAnalizador_Sintactico(VentanaAnalizadorBase):
    def __init__(self, parent, iconos):
        super().__init__(parent, iconos, titulo="Analizador Sintáctico")

    def analizar(self):
        try:
            if not self.contenido_gramatica or not self.contenido_programa:
                messagebox.showwarning("Advertencia", "Debe cargar ambos archivos.")
                return

            lex = AlgoritmoAnalizarSintactico()
            programa = "\n".join(self.contenido_programa)
            trazos,tokens,errores,tabla_lr,terminales, no_terminales, producciones=lex.analizar(self.contenido_gramatica, programa)
            dibuja_tabla_Algortimo_Sintactico(self.root2, trazos)

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

class AlgoritmoAnalizador_SintacticoFinal(VentanaAnalizadorBase):
    def __init__(self, parent, iconos):
        super().__init__(parent, iconos, titulo="Analizador Sintáctico Final")

    def analizar(self):
        try:
            if not self.contenido_gramatica or not self.contenido_programa:
                messagebox.showwarning("Advertencia", "Debe cargar ambos archivos.")
                return

            lex=AlgoritmoAnalizarSintactico()
            programa="\n".join(self.contenido_programa)
            trazos,tokens,errores,tabla_lr,terminales, no_terminales, producciones=lex.analizar(self.contenido_gramatica, programa)

            #dibuja_tabla_LR(self.root2, tabla_lr, terminales, no_terminales, producciones)
            dibuja_resultados_completos(self.root2, tabla_lr, terminales, no_terminales, producciones,trazos,tokens,errores)   

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")
