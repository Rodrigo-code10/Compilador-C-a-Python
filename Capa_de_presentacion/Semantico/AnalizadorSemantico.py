import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, Toplevel
import sys
from pathlib import Path
import subprocess
import os

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from Capa_de_persistencia.Analizador_Semantico.AlgoritmoSemantico import AlgoritmoSemantico
from Capa_de_persistencia.Analizador_Semantico.AlgoritmoSemanticoFinal import AlgoritmoSemanticoFinal
from Capa_de_presentacion.Tablas import dibuja_resultados_semanticos, dibuja_resultados_semantico_final 

COLOR_FONDO = "#F5F7FA"
COLOR_PANEL = "#232D4D"
COLOR_HEADER = "#0C2D57"
COLOR_BOTON = "#0C2D57"
COLOR_BOTON_HOVER = "#5475D4"
COLOR_TEXTO_BLANCO = "#FFFFFF"

class Base:
    def __init__(self, parent, iconos):
        self.parent = parent
        self.iconos = iconos
        self.root2 = tk.Toplevel(parent)
        self.root2.title("Analizador Semántico")
        self.root2.geometry("950x600")
        self.root2.configure(bg=COLOR_FONDO)

    def boton_regresar(self, actual, padre, iconos):
        boton = tk.Button(self.root2, text=" Regresar", width=120, image=iconos["Regresar"],
                        compound="left", command=lambda: self.regresar(actual, padre),
                        bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 11), relief="flat", bd=0)
        boton.pack(pady=10)
        boton.bind("<Enter>", self.on_enter)
        boton.bind("<Leave>", self.on_leave)
        return boton

    def regresar(self, actual, padre):
        actual.destroy()
        if padre:
            padre.deiconify()

    def on_enter(self, e):
        if e.widget["state"] != "disabled":
            e.widget.config(bg=COLOR_BOTON_HOVER)

    def on_leave(self, e):
        if e.widget["state"] != "disabled":
            e.widget.config(bg=COLOR_BOTON)


class AnalizadorSemantico(Base):
    #Ventana principal del Analizador Semántico
    def __init__(self, root, iconos):
        self.iconos = iconos
        self.root2 = tk.Toplevel(root)
        self.root2.title("Analizador Semántico")
        self.root2.geometry("1000x700")
        self.root2.configure(bg=COLOR_FONDO)

        self.menu()
        self.boton_regresar(self.root2, None, self.iconos)

    def menu(self):
        frame_menu = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_menu.pack(padx=30, pady=20, fill="x")
        
        lbl_seleccione = tk.Label(frame_menu, text="Seleccione la acción a realizar:",
                                bg=COLOR_FONDO, fg=COLOR_HEADER, 
                                font=("Montserrat", 18))
        lbl_seleccione.grid(row=0, column=0, columnspan=2, sticky="w", padx=(0, 20), pady=8)

        opciones = [
        ("Analizador Sintáctico-Semántico", 
        self.iniciar_Analizador_Semantico, 
        self.iconos.get("Semantico2")),
        ("Analizador Semántico LR Final", 
        self.iniciar_Analizador_SemanticoFinal, 
        self.iconos.get("AnalisisFinal"))
    ]

        for i, (texto, comando, icono) in enumerate(opciones):
            if i == 0:
                row, col, span = 1, 0, 1
            else:
                row, col, span = 1, 1, 1

            frame_opcion = tk.Frame(frame_menu, bg=COLOR_FONDO, relief="ridge", bd=1)
            frame_opcion.grid(row=row, column=col, columnspan=span,
                            padx=10, pady=10, sticky="nsew")

            boton = tk.Button(frame_opcion, text=texto,
                            image=icono, compound="top",
                            command=comando, bg=COLOR_BOTON,
                            fg=COLOR_TEXTO_BLANCO,
                            font=("Montserrat", 14),
                            relief="flat",
                            padx=10, pady=15)
            boton.pack(expand=False, fill="both")
            boton.bind("<Enter>", self.on_enter)
            boton.bind("<Leave>", self.on_leave)
        frame_flexbison = tk.Frame(frame_menu, bg=COLOR_FONDO, relief="ridge", bd=1)
        frame_flexbison.grid(row=2, column=0, columnspan=2, padx=10, pady=20, sticky="nsew")
        
        boton_flexbison = tk.Button(frame_flexbison, text="Analizador Flex-Bison",
                                   image=self.iconos.get("FlexBison", self.iconos.get("Flex")), 
                                   compound="top",
                                   command=self.iniciar_Flex_Bison, 
                                   bg="#0C2D57",  
                                   fg=COLOR_TEXTO_BLANCO,
                                   font=("Montserrat", 14, "bold"),
                                   relief="flat",
                                   padx=10, pady=15)
        boton_flexbison.pack(expand=True, fill="both")
        boton_flexbison.bind("<Enter>", lambda e: e.widget.config(bg="#5475D4"))
        boton_flexbison.bind("<Leave>", lambda e: e.widget.config(bg="#0C2D57"))    

        for i in range(2):
            frame_menu.grid_columnconfigure(i, weight=1, uniform="equal")
        
        frame_menu.grid_rowconfigure(1, weight=1)
        frame_menu.grid_rowconfigure(2, weight=1)
        
        for i in range(1, 4):
            frame_menu.grid_rowconfigure(i, weight=1)

    def iniciar_Analizador_Semantico(self):
        self.root2.withdraw()
        AlgoritmoAnalizador_Semantico(self.root2, self.iconos)
    def iniciar_Analizador_SemanticoFinal(self): 
        self.root2.withdraw()
        AlgoritmoAnalizador_SemanticoFinal(self.root2, self.iconos)
    def iniciar_Flex_Bison(self):
        self.root2.withdraw()
        Analizar_Flex_Bison(self.root2, self.iconos)

class VentanaAnalizadorSemanticoBase(Base):
    def __init__(self, parent, iconos, titulo="Analizador Semántico Base"):
        self.parent = parent
        self.iconos = iconos
        self.root2 = tk.Toplevel(parent)
        self.root2.title(titulo)
        self.root2.geometry("1400x800")
        self.root2.configure(bg=COLOR_FONDO)

        self.contenido_gramatica = None
        self.contenido_acciones = None
        self.contenido_programa = None

        self.encabezado()
        self.controles_triples()
        self.area_texto_triple()
        self.boton_regresar(self.root2, self.parent, self.iconos)

    def encabezado(self):
        lbl = tk.Label(self.root2, text=self.root2.title(),
                    bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                    font=("Montserrat", 14, "bold"), pady=10)
        lbl.pack(fill="x")

    def controles_triples(self):
        self.frame_controles = tk.Frame(self.root2, bg=COLOR_FONDO)
        self.frame_controles.pack(padx=20, pady=15, fill="x")

        # Configurar rejilla con 3 columnas
        for col in range(3):
            self.frame_controles.columnconfigure(col, weight=1)

        # COLUMNA 1: Gramática
        lbl_gram = tk.Label(self.frame_controles, text="Seleccione gramática:",
                        bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_gram.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=8)

        self.entry_gram = tk.Entry(self.frame_controles, width=30, state="readonly",
                                font=("Consolas", 9), bg="#FFFFFF",
                                fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_gram.grid(row=1, column=0, padx=5, pady=8, sticky="ew")

        boton_abrir_gram = tk.Button(self.frame_controles, text=" Abrir", width=100,
                                    image=self.iconos["Abrir"], compound="left",
                                    command=lambda: self.abrir_archivo_tipo("gramatica"),
                                    bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                                    font=("Montserrat", 9), relief="flat", bd=0)
        boton_abrir_gram.grid(row=0, column=0, sticky="e", padx=(0, 10))
        boton_abrir_gram.bind("<Enter>", self.on_enter)
        boton_abrir_gram.bind("<Leave>", self.on_leave)

        # COLUMNA 2: Acciones Semánticas
        lbl_acc = tk.Label(self.frame_controles, text="Seleccione acciones semánticas:",
                        bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_acc.grid(row=0, column=1, sticky="w", padx=(10, 10), pady=8)

        self.entry_acc = tk.Entry(self.frame_controles, width=30, state="readonly",
                                font=("Consolas", 9), bg="#FFFFFF",
                                fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_acc.grid(row=1, column=1, padx=5, pady=8, sticky="ew")

        boton_abrir_acc = tk.Button(self.frame_controles, text=" Abrir", width=100,
                                image=self.iconos["Abrir"], compound="left",
                                command=lambda: self.abrir_archivo_tipo("acciones"),
                                bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                                font=("Montserrat", 9), relief="flat", bd=0)
        boton_abrir_acc.grid(row=0, column=1, sticky="e", padx=(0, 10))
        boton_abrir_acc.bind("<Enter>", self.on_enter)
        boton_abrir_acc.bind("<Leave>", self.on_leave)

        # COLUMNA 3: Programa fuente
        lbl_prog = tk.Label(self.frame_controles, text="Seleccione código fuente:",
                        bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_prog.grid(row=0, column=2, sticky="w", padx=(10, 0), pady=8)

        self.entry_prog = tk.Entry(self.frame_controles, width=30, state="readonly",
                                font=("Consolas", 9), bg="#FFFFFF",
                                fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_prog.grid(row=1, column=2, padx=5, pady=8, sticky="ew")

        boton_abrir_prog = tk.Button(self.frame_controles, text=" Abrir", width=100,
                                    image=self.iconos["Abrir"], compound="left",
                                    command=lambda: self.abrir_archivo_tipo("programa"),
                                    bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                                    font=("Montserrat", 9), relief="flat", bd=0)
        boton_abrir_prog.grid(row=0, column=2, sticky="e", padx=(0, 10))
        boton_abrir_prog.bind("<Enter>", self.on_enter)
        boton_abrir_prog.bind("<Leave>", self.on_leave)

        # BOTONES ANALIZAR Y LIMPIAR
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

    def area_texto_triple(self):
        frame_paneles = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_paneles.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        for col in range(3):
            frame_paneles.columnconfigure(col, weight=1)
        frame_paneles.rowconfigure(0, weight=1)

        # Panel 1: Gramática
        frame_gram = tk.Frame(frame_paneles, bg=COLOR_FONDO)
        frame_gram.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

        lbl_gram = tk.Label(frame_gram, text="GRAMÁTICA",
                        bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 11, "bold"), padx=10, pady=5)
        lbl_gram.pack(fill="x")

        self.area_gramatica = scrolledtext.ScrolledText(frame_gram, font=("Consolas", 10),
                                                    wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                    relief="solid", bd=1)
        self.area_gramatica.pack(fill="both", expand=True)
        self.area_gramatica.config(state="disabled")

        # Panel 2: Acciones Semánticas
        frame_acc = tk.Frame(frame_paneles, bg=COLOR_FONDO)
        frame_acc.grid(row=0, column=1, sticky="nsew", padx=(5, 5))

        lbl_acc = tk.Label(frame_acc, text="ACCIONES SEMÁNTICAS",
                        bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 11, "bold"), padx=10, pady=5)
        lbl_acc.pack(fill="x")

        self.area_acciones = scrolledtext.ScrolledText(frame_acc, font=("Consolas", 10),
                                                    wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                    relief="solid", bd=1)
        self.area_acciones.pack(fill="both", expand=True)
        self.area_acciones.config(state="disabled")

        # Panel 3: Programa Fuente
        frame_prog = tk.Frame(frame_paneles, bg=COLOR_FONDO)
        frame_prog.grid(row=0, column=2, sticky="nsew", padx=(5, 0))

        lbl_prog = tk.Label(frame_prog, text="CÓDIGO FUENTE",
                        bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 11, "bold"), padx=10, pady=5)
        lbl_prog.pack(fill="x")

        self.area_programa = scrolledtext.ScrolledText(frame_prog, font=("Consolas", 10),
                                                    wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                    relief="solid", bd=1)
        self.area_programa.pack(fill="both", expand=True)
        self.area_programa.config(state="disabled")

    def abrir_archivo_tipo(self, tipo):
        tipo = tipo.lower().strip()
        
        if tipo == "gramatica":
            tipo_texto = "gramática"
            tipos_archivo = [("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        elif tipo == "acciones":
            tipo_texto = "acciones semánticas"
            tipos_archivo = [("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        else:  # programa
            tipo_texto = "código fuente"
            tipos_archivo = [("Archivos C", "*.c"), ("Archivos de texto", "*.txt"), 
                        ("Todos los archivos", "*.*")]

        ruta = filedialog.askopenfilename(
            parent=self.root2,
            title=f"Seleccione {tipo_texto}",
            initialdir=Path(__file__).parent.parent.parent / "Capa_de_persistencia" / "Pruebas",
            filetypes=tipos_archivo
        )

        if not ruta:
            return
        
        if tipo == "gramatica":
            entry = self.entry_gram
        elif tipo == "acciones":
            entry = self.entry_acc
        else:
            entry = self.entry_prog

        entry.config(state="normal")
        entry.delete(0, tk.END)
        entry.insert(0, ruta)
        entry.config(state="readonly")

        self.mostrar_contenido_archivo(ruta, tipo)

        # Habilitar botones si todos los archivos están cargados
        if self.entry_gram.get() and self.entry_acc.get() and self.entry_prog.get():
            self.boton_analizar.config(state="normal", bg=COLOR_BOTON)
            self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

    def mostrar_contenido_archivo(self, ruta, tipo):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()

            if tipo == "gramatica":
                area = self.area_gramatica
                self.contenido_gramatica = contenido.strip().splitlines()
            elif tipo == "acciones":
                area = self.area_acciones
                self.contenido_acciones = ruta  # Guardar ruta para AlgoritmoSemantico
            else:
                area = self.area_programa
                self.contenido_programa = contenido.strip().splitlines()

            area.config(state="normal")
            area.delete("1.0", tk.END)
            area.insert(tk.END, contenido)
            area.config(state="disabled")

        except Exception as e:
            mensaje_error = f"Error al abrir archivo: {str(e)}"
            area.config(state="normal")
            area.delete("1.0", tk.END)
            area.insert(tk.END, mensaje_error)
            area.config(state="disabled")

    def limpiar(self):
        for entry in [self.entry_gram, self.entry_acc, self.entry_prog]:
            entry.config(state="normal")
            entry.delete(0, tk.END)
            entry.config(state="readonly")

        for area in [self.area_gramatica, self.area_acciones, self.area_programa]:
            area.config(state="normal")
            area.delete("1.0", tk.END)
            area.config(state="disabled")

        self.contenido_gramatica = None
        self.contenido_acciones = None
        self.contenido_programa = None

        self.boton_analizar.config(state="disabled", bg="#CCCCCC")
        self.boton_limpiar.config(state="disabled", bg="#CCCCCC")


class AlgoritmoAnalizador_Semantico(VentanaAnalizadorSemanticoBase):
    #Ventana para el Analizador Sintáctico-Semántico
    def __init__(self, parent, iconos):
        super().__init__(parent, iconos, titulo="Analizador Sintáctico-Semántico")

    def analizar(self):
        try:
            if not self.contenido_gramatica or not self.contenido_acciones or not self.contenido_programa:
                messagebox.showwarning("Advertencia", "Debe cargar los 3 archivos.")
                return

            # Ejecutar análisis pasando directamente las listas de líneas
            lex = AlgoritmoSemantico()
            
            # Convertir programa a string
            programa_str = "\n".join(self.contenido_programa)
            
            camino, tokens, errores, tabla_lr, terminales, no_terminales, producciones = \
                lex.analizar(
                    self.contenido_gramatica,      # Lista de líneas
                    programa_str,                   # String del programa
                    self.contenido_acciones         # Ruta del archivo de acciones
                )

            if camino is None:
                messagebox.showerror("Error", "Error al cargar las acciones semánticas.")
                return

            # Mostrar resultados
            dibuja_resultados_semanticos(
                self.root2, 
                tabla_lr, 
                terminales, 
                no_terminales, 
                producciones,
                camino, 
                tokens, 
                errores,
                lex.resultado_final
            )

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")
            import traceback
            traceback.print_exc()
            

class AlgoritmoAnalizador_SemanticoFinal(Base):
    # Analizador Semántico Final - Código fuente en C
    def __init__(self, parent, iconos):
        self.parent = parent
        self.iconos = iconos
        self.root2 = tk.Toplevel(parent)
        self.root2.title("Analizador Semántico LR - Final")
        self.root2.geometry("1400x800")
        self.root2.configure(bg=COLOR_FONDO)

        self.contenido_programa = None
        
        self.encabezado()
        self.controles_simple()
        self.area_texto_simple()
        self.boton_regresar(self.root2, self.parent, self.iconos)

    def encabezado(self):
        lbl = tk.Label(self.root2, text="Analizador Semántico LR - Final",
                    bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                    font=("Montserrat", 14, "bold"), pady=10)
        lbl.pack(fill="x")

    def controles_simple(self):
        frame_controles = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_controles.pack(padx=20, pady=15, fill="x")

        lbl_prog = tk.Label(frame_controles, text="Seleccione programa fuente (C):",
                        bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_prog.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=8)

        self.entry_prog = tk.Entry(frame_controles, width=60, state="readonly",
                                font=("Consolas", 10), bg="#FFFFFF",
                                fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_prog.grid(row=1, column=0, padx=5, pady=8, sticky="ew")

        boton_abrir = tk.Button(frame_controles, text=" Abrir", width=100,
                            image=self.iconos["Abrir"], compound="left",
                            command=self.abrir_programa,
                            bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                            font=("Montserrat", 10), relief="flat", bd=0)
        boton_abrir.grid(row=0, column=0, sticky="e", padx=(0, 10))
        boton_abrir.bind("<Enter>", self.on_enter)
        boton_abrir.bind("<Leave>", self.on_leave)

        frame_controles.columnconfigure(0, weight=1)

        # Botones de acción
        frame_botones = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_botones.pack(pady=15)

        self.boton_analizar = tk.Button(frame_botones, text="Analizar", width=150,
                                    image=self.iconos["Analizar"], compound="left",
                                    state="disabled", command=self.analizar,
                                    bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                    font=("Montserrat", 11, "bold"), relief="flat", bd=0)
        self.boton_analizar.pack(side="left", padx=10)

        self.boton_limpiar = tk.Button(frame_botones, text=" Limpiar", width=120,
                                    image=self.iconos["Limpiar"], compound="left",
                                    state="disabled", command=self.limpiar,
                                    bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                    font=("Montserrat", 10), relief="flat", bd=0)
        self.boton_limpiar.pack(side="left", padx=10)

    def area_texto_simple(self):
        frame_panel = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_panel.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        lbl_prog = tk.Label(frame_panel, text="CÓDIGO FUENTE (C)",
                        bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                        font=("Montserrat", 12, "bold"), padx=10, pady=5)
        lbl_prog.pack(fill="x")

        self.area_programa = scrolledtext.ScrolledText(frame_panel, font=("Consolas", 11),
                                                    wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                    relief="solid", bd=1)
        self.area_programa.pack(fill="both", expand=True)
        self.area_programa.config(state="disabled")

    def abrir_programa(self):
        ruta = filedialog.askopenfilename(
            parent=self.root2,
            title="Seleccione código fuente en C",
            initialdir=Path(__file__).parent.parent.parent / "Capa_de_persistencia" / "Pruebas",
            filetypes=[("Archivos C", "*.c"), ("Archivos de texto", "*.txt"), 
                    ("Todos los archivos", "*.*")]
        )

        if not ruta:
            return

        self.entry_prog.config(state="normal")
        self.entry_prog.delete(0, tk.END)
        self.entry_prog.insert(0, ruta)
        self.entry_prog.config(state="readonly")

        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()

            self.contenido_programa = contenido

            self.area_programa.config(state="normal")
            self.area_programa.delete("1.0", tk.END)
            self.area_programa.insert(tk.END, contenido)
            self.area_programa.config(state="disabled")

            self.boton_analizar.config(state="normal", bg=COLOR_BOTON)
            self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

        except Exception as e:
            messagebox.showerror("Error", f"Error al abrir archivo:\n{str(e)}")

    def limpiar(self):
        self.entry_prog.config(state="normal")
        self.entry_prog.delete(0, tk.END)
        self.entry_prog.config(state="readonly")

        self.area_programa.config(state="normal")
        self.area_programa.delete("1.0", tk.END)
        self.area_programa.config(state="disabled")

        self.contenido_programa = None
        self.boton_analizar.config(state="disabled", bg="#CCCCCC")
        self.boton_limpiar.config(state="disabled", bg="#CCCCCC")

    def analizar(self):
        if not self.contenido_programa:
            messagebox.showwarning("Advertencia", "Debe cargar un archivo de código fuente.")
            return

        try:
            lex = AlgoritmoSemanticoFinal()
            
            resultado = lex.analizar(self.contenido_programa)
            
            if resultado is None:
                messagebox.showerror("Error", "Error durante el análisis.")
                return
            
            camino, tokens, errores, tabla_lr, terminales, no_terminales, producciones, codigo_python = resultado

            # Mostrar resultados completos
            dibuja_resultados_semantico_final(
                self.root2,
                tabla_lr,
                terminales,
                no_terminales,
                producciones,
                camino,
                tokens,
                errores,
                codigo_python,
                self.contenido_programa
            )

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{e}")
            import traceback
            traceback.print_exc()
            
        
class Analizar_Flex_Bison(Base):
    def __init__(self, parent, iconos=None):
        super().__init__(parent, iconos)
        self.root2.geometry("1200x800")
        self.root2.title("Visualizador Flex-Bison")

        self.archivo_flex = None
        self.archivo_bison = None

        # Variables para control de compilación
        self.compilacion_exitosa = False
        self.compilador_path = None
        self.workdir_compilacion = None

        self.encabezado()
        self.controles_simples()
        self.area_texto_paneles()
        self.botones_accion()
        self.boton_regresar(self.root2, self.parent, self.iconos)

    def encabezado(self):
        lbl = tk.Label(self.root2, text="Visualizador Flex-Bison",
                       bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                       font=("Montserrat", 14, "bold"), pady=10)
        lbl.pack(fill="x")

    def controles_simples(self):
        frame_controles = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_controles.pack(padx=20, pady=15, fill="x")

        for col in range(2):
            frame_controles.columnconfigure(col, weight=1)

        # Archivo flex
        frame_flex = tk.Frame(frame_controles, bg=COLOR_FONDO)
        frame_flex.grid(row=0, column=0, sticky="ew", padx=(0, 10), pady=5)

        lbl_flex = tk.Label(frame_flex, text="Archivo Flex (.l):",
                            bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_flex.grid(row=0, column=0, sticky="w", pady=5)

        self.entry_flex = tk.Entry(frame_flex, width=40, state="readonly",
                                   font=("Consolas", 9), bg="#FFFFFF",
                                   fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_flex.grid(row=1, column=0, sticky="ew", pady=5)

        btn_flex = tk.Button(frame_flex, text="Abrir Flex", width=120,
                             command=lambda: self.abrir_archivo("flex"),
                             bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                             font=("Montserrat", 10), relief="flat")
        btn_flex.grid(row=2, column=0, pady=5)

        frame_flex.columnconfigure(0, weight=1)

        # Archivo bison
        frame_bison = tk.Frame(frame_controles, bg=COLOR_FONDO)
        frame_bison.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=5)

        lbl_bison = tk.Label(frame_bison, text="Archivo Bison (.y):",
                             bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_bison.grid(row=0, column=0, sticky="w", pady=5)

        self.entry_bison = tk.Entry(frame_bison, width=40, state="readonly",
                                    font=("Consolas", 9), bg="#FFFFFF",
                                    fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_bison.grid(row=1, column=0, sticky="ew", pady=5)

        btn_bison = tk.Button(frame_bison, text="Abrir Bison", width=120,
                              command=lambda: self.abrir_archivo("bison"),
                              bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                              font=("Montserrat", 10), relief="flat")
        btn_bison.grid(row=2, column=0, pady=5)

        frame_bison.columnconfigure(0, weight=1)

    def area_texto_paneles(self):
        frame_paneles = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_paneles.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        for col in range(2):
            frame_paneles.columnconfigure(col, weight=1)
        frame_paneles.rowconfigure(0, weight=1)

        # Panel flex
        frame_flex = tk.Frame(frame_paneles, bg=COLOR_FONDO, relief="ridge", bd=1)
        frame_flex.grid(row=0, column=0, sticky="nsew", padx=(0, 5), pady=5)

        lbl_flex = tk.Label(frame_flex, text="CONTENIDO FLEX (.l)",
                            bg="#0C2D57", fg=COLOR_TEXTO_BLANCO,
                            font=("Montserrat", 12, "bold"), pady=8)
        lbl_flex.pack(fill="x")

        self.text_flex = scrolledtext.ScrolledText(frame_flex, font=("Consolas", 10),
                                                   wrap="word", bg="#FFFFFF", fg="#333333")
        self.text_flex.pack(fill="both", expand=True, padx=5, pady=5)
        self.text_flex.config(state="disabled")

        # Panel bison
        frame_bison = tk.Frame(frame_paneles, bg=COLOR_FONDO, relief="ridge", bd=1)
        frame_bison.grid(row=0, column=1, sticky="nsew", padx=(5, 0), pady=5)

        lbl_bison = tk.Label(frame_bison, text="CONTENIDO BISON (.y)",
                             bg="#0C2D57", fg=COLOR_TEXTO_BLANCO,
                             font=("Montserrat", 12, "bold"), pady=8)
        lbl_bison.pack(fill="x")

        self.text_bison = scrolledtext.ScrolledText(frame_bison, font=("Consolas", 10),
                                                    wrap="word", bg="#FFFFFF", fg="#333333")
        self.text_bison.pack(fill="both", expand=True, padx=5, pady=5)
        self.text_bison.config(state="disabled")

    def botones_accion(self):
        frame_botones = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_botones.pack(pady=10)

        self.btn_limpiar = tk.Button(frame_botones, text="Limpiar", width=10,
                                     command=self.limpiar_todo,
                                     bg="#e74c3c", fg=COLOR_TEXTO_BLANCO,
                                     font=("Montserrat", 11, "bold"),
                                     relief="flat", padx=20, pady=8)
        self.btn_limpiar.pack(side=tk.LEFT, padx=10)

        # Botón continuar (oculto hasta cargar ambos archivos)
        self.btn_continuar = tk.Button(
            frame_botones,
            text="Continuar",
            width=10,
            compound="center",
            command=self.continuar_a_programa,
            bg="#00471e", fg=COLOR_TEXTO_BLANCO,
            font=("Montserrat", 11), relief="flat", bd=0,
            padx=20, pady=8
        )
        self.btn_continuar.bind("<Enter>", lambda e: e.widget.config(bg="#013818"))
        self.btn_continuar.bind("<Leave>", lambda e: e.widget.config(bg="#055b29"))

    def abrir_archivo(self, tipo):
        if tipo == "flex":
            tipos_archivo = [("Archivos Flex", "*.l"), ("Todos los archivos", "*.*")]
            titulo = "Seleccione archivo Flex (.l)"
        else:
            tipos_archivo = [("Archivos Bison", "*.y"), ("Todos los archivos", "*.*")]
            titulo = "Seleccione archivo Bison (.y)"

        ruta = filedialog.askopenfilename(title=titulo, filetypes=tipos_archivo, parent=self.root2)
        if not ruta:
            return

        try:
            with open(ruta, 'r', encoding='utf-8') as f:
                contenido = f.read()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}", parent=self.root2)
            return

        if tipo == "flex":
            self.archivo_flex = ruta
            self.entry_flex.config(state="normal")
            self.entry_flex.delete(0, tk.END)
            self.entry_flex.insert(0, ruta)
            self.entry_flex.config(state="readonly")

            self.text_flex.config(state="normal")
            self.text_flex.delete('1.0', tk.END)
            self.text_flex.insert('1.0', contenido)
            self.text_flex.config(state="disabled")
        else:
            self.archivo_bison = ruta
            self.entry_bison.config(state="normal")
            self.entry_bison.delete(0, tk.END)
            self.entry_bison.insert(0, ruta)
            self.entry_bison.config(state="readonly")

            self.text_bison.config(state="normal")
            self.text_bison.delete('1.0', tk.END)
            self.text_bison.insert('1.0', contenido)
            self.text_bison.config(state="disabled")

        # Si ambos archivos cargados, mostrar botón continuar
        if self.archivo_flex and self.archivo_bison:
            if not self.btn_continuar.winfo_ismapped():
                self.btn_continuar.pack(side=tk.LEFT, padx=10)

    def limpiar_todo(self):
        self.entry_flex.config(state="normal")
        self.entry_flex.delete(0, tk.END)
        self.entry_flex.config(state="readonly")

        self.entry_bison.config(state="normal")
        self.entry_bison.delete(0, tk.END)
        self.entry_bison.config(state="readonly")

        self.text_flex.config(state="normal")
        self.text_flex.delete('1.0', tk.END)
        self.text_flex.config(state="disabled")

        self.text_bison.config(state="normal")
        self.text_bison.delete('1.0', tk.END)
        self.text_bison.config(state="disabled")

        self.archivo_flex = None
        self.archivo_bison = None
        self.compilacion_exitosa = False
        self.compilador_path = None
        self.workdir_compilacion = None

        if self.btn_continuar.winfo_ismapped():
            self.btn_continuar.pack_forget()

    def continuar_a_programa(self):
        if not (self.archivo_flex and self.archivo_bison):
            messagebox.showwarning("Faltan archivos", 
                                 "Debe cargar tanto .l como .y.", 
                                 parent=self.root2)
            return

        # Directorio donde están los archivos .l y .y
        workdir = Path(self.archivo_flex).parent
        self.workdir_compilacion = str(workdir)

        # CREAR estructura de carpetas necesarias
        carpeta_persistencia = workdir / "src" / "persistencia" / "txt"
        carpeta_persistencia.mkdir(parents=True, exist_ok=True)

        def run_and_capture(cmd, cwd):
            try:
                proc = subprocess.run(
                    cmd, 
                    cwd=cwd, 
                    check=False, 
                    capture_output=True, 
                    text=True, 
                    shell=False
                )
                out = (proc.stdout or "") + (proc.stderr or "")
                return proc.returncode, out
            except Exception as e:
                return 1, str(e)

        # Ejecutar flex
        flex_cmd = ["flex", str(self.archivo_flex)]
        rc, out = run_and_capture(flex_cmd, cwd=self.workdir_compilacion)
        if rc != 0:
            self._mostrar_error_compilacion("Flex falló", flex_cmd, out)
            return
        
        lex_yy_path = workdir / "lex.yy.c"
        if not lex_yy_path.exists():
            self._mostrar_error_compilacion(
                "Flex no generó lex.yy.c",
                flex_cmd,
                "El archivo lex.yy.c no se creó. Revisa los permisos."
            )
            return

        # Ejecutar bison
        bison_cmd = ["bison", "-d", str(self.archivo_bison)]
        rc, out = run_and_capture(bison_cmd, cwd=self.workdir_compilacion)
        if rc != 0:
            self._mostrar_error_compilacion(" Bison falló", bison_cmd, out)
            return

        bison_base = Path(self.archivo_bison).stem  # "semantico"
        tab_c_path = workdir / f"{bison_base}.tab.c"
        tab_h_path = workdir / f"{bison_base}.tab.h"
        
        if not tab_c_path.exists() or not tab_h_path.exists():
            self._mostrar_error_compilacion(
                "Bison no generó archivos .tab",
                bison_cmd,
                f"Se esperaba:\n- {tab_c_path}\n- {tab_h_path}"
            )
            return

        # Compilar con gcc
        compilador_dest = workdir / "compilador"
        
        #  Con -lfl
        gcc_cmd = [
            "gcc",
            "-o", str(compilador_dest),
            str(lex_yy_path),
            str(tab_c_path),
            "-lfl"
        ]
        
        rc, out = run_and_capture(gcc_cmd, cwd=self.workdir_compilacion)
        
        if rc != 0:
            # Sin -lfl
            gcc_cmd_retry = [
                "gcc",
                "-o", str(compilador_dest),
                str(lex_yy_path),
                str(tab_c_path)
            ]
            rc2, out2 = run_and_capture(gcc_cmd_retry, cwd=self.workdir_compilacion)
            
            if rc2 != 0:
                self._mostrar_error_compilacion(
                    "GCC falló",
                    gcc_cmd + ["(reintento sin -lfl)"],
                    out + "\n\n=== REINTENTO SIN -lfl ===\n" + out2
                )
                return
            else:
                out = out + "\n\n✓ REINTENTO sin -lfl fue exitoso"

        if not compilador_dest.exists():
            self._mostrar_error_compilacion(
                "Compilador no generado",
                gcc_cmd,
                f"El ejecutable no se creó en {compilador_dest}"
            )
            return

        # ÉXITO
        self.compilacion_exitosa = True
        self.compilador_path = str(compilador_dest)
        
        messagebox.showinfo(
            "Éxito",
            f"Compilación completada.\n\n"
            f"Ejecutable: {self.compilador_path}\n"
            f"Workdir: {self.workdir_compilacion}\n"
            f"Carpeta de salida: {carpeta_persistencia}",
            parent=self.root2
        )

        self.root2.destroy()
        FlexBisonPrograma(
            self.parent,
            self.iconos,
            compilador_path=self.compilador_path,
            workdir=self.workdir_compilacion,
            carpeta_salida=str(carpeta_persistencia)
        )

    def _mostrar_error_compilacion(self, titulo, cmd, salida):
        win = Toplevel(self.root2)
        win.title(titulo)
        txt = scrolledtext.ScrolledText(win, font=("Consolas", 10), width=120, height=30)
        txt.pack(fill="both", expand=True)
        txt.insert("1.0", f"Comando:\n{' '.join(cmd)}\n\nSalida:\n{salida}")
        txt.config(state="disabled")
        messagebox.showerror("Error de compilación", f"{titulo}. Revisa la salida detallada.", parent=self.root2)


class FlexBisonPrograma(Base):
    def __init__(self, parent, iconos=None, compilador_path=None, workdir=None, carpeta_salida=None):
        super().__init__(parent, iconos)
        self.parent = parent
        self.iconos = iconos or {}
        self.root2 = tk.Toplevel(parent)
        self.root2.title("Analizador Semántico LR - Final")
        self.root2.geometry("1200x800")
        self.root2.configure(bg=COLOR_FONDO)

        self.compilador_path = compilador_path
        self.workdir = workdir or os.getcwd()
        self.carpeta_salida = carpeta_salida  # Ubicación de salida
        self.contenido_programa = None

        self.encabezado()
        self.controles_simple()
        self.area_texto_simple()
        self.boton_regresar(self.root2, self.parent, self.iconos)

    def encabezado(self):
        lbl = tk.Label(self.root2, text="Analizador Semántico LR - Final",
                       bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                       font=("Montserrat", 14, "bold"), pady=10)
        lbl.pack(fill="x")

    def controles_simple(self):
        frame_controles = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_controles.pack(padx=20, pady=15, fill="x")

        lbl_prog = tk.Label(frame_controles, text="Seleccione programa fuente (C):",
                            bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 11))
        lbl_prog.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=8)

        self.entry_prog = tk.Entry(frame_controles, width=60, state="readonly",
                                   font=("Consolas", 10), bg="#FFFFFF",
                                   fg=COLOR_HEADER, relief="solid", bd=1)
        self.entry_prog.grid(row=1, column=0, padx=5, pady=8, sticky="ew")

        boton_abrir = tk.Button(frame_controles, text=" Abrir", width=100,
                                compound="left",
                                command=self.abrir_programa,
                                bg=COLOR_BOTON, fg=COLOR_TEXTO_BLANCO,
                                font=("Montserrat", 10), relief="flat", bd=0)
        boton_abrir.grid(row=0, column=0, sticky="e", padx=(0, 10))

        frame_controles.columnconfigure(0, weight=1)

        # Botones de acción
        frame_botones = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_botones.pack(pady=15)

        self.boton_analizar = tk.Button(frame_botones, text="Analizar", width=150,
                                        compound="left",
                                        state="disabled", command=self.analizar,
                                        bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                        font=("Montserrat", 11, "bold"), relief="flat", bd=0)
        self.boton_analizar.pack(side="left", padx=10)

        self.boton_limpiar = tk.Button(frame_botones, text=" Limpiar", width=120,
                                       compound="left",
                                       state="disabled", command=self.limpiar,
                                       bg="#CCCCCC", fg=COLOR_TEXTO_BLANCO,
                                       font=("Montserrat", 10), relief="flat", bd=0)
        self.boton_limpiar.pack(side="left", padx=10)

    def area_texto_simple(self):
        frame_panel = tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_panel.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        lbl_prog = tk.Label(frame_panel, text="CÓDIGO FUENTE (C)",
                            bg=COLOR_HEADER, fg=COLOR_TEXTO_BLANCO,
                            font=("Montserrat", 12, "bold"), padx=10, pady=5)
        lbl_prog.pack(fill="x")

        self.area_programa = scrolledtext.ScrolledText(frame_panel, font=("Consolas", 11),
                                                       wrap="word", bg="#FFFFFF", fg=COLOR_HEADER,
                                                       relief="solid", bd=1)
        self.area_programa.pack(fill="both", expand=True)
        self.area_programa.config(state="disabled")

    def abrir_programa(self):
        ruta = filedialog.askopenfilename(
            parent=self.root2,
            title="Seleccione código fuente en C",
            initialdir=self.workdir,
            filetypes=[("Archivos C", "*.c"), ("Archivos de texto", "*.txt"),
                       ("Todos los archivos", "*.*")]
        )

        if not ruta:
            return

        self.entry_prog.config(state="normal")
        self.entry_prog.delete(0, tk.END)
        self.entry_prog.insert(0, ruta)
        self.entry_prog.config(state="readonly")

        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
            self.contenido_programa = ruta
            self.area_programa.config(state="normal")
            self.area_programa.delete("1.0", tk.END)
            self.area_programa.insert(tk.END, contenido)
            self.area_programa.config(state="disabled")

            self.boton_analizar.config(state="normal", bg=COLOR_BOTON)
            self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)
        except Exception as e:
            messagebox.showerror("Error", f"Error al abrir archivo:\n{e}", parent=self.root2)

    def limpiar(self):
        self.entry_prog.config(state="normal")
        self.entry_prog.delete(0, tk.END)
        self.entry_prog.config(state="readonly")

        self.area_programa.config(state="normal")
        self.area_programa.delete("1.0", tk.END)
        self.area_programa.config(state="disabled")

        self.contenido_programa = None
        self.boton_analizar.config(state="disabled", bg="#CCCCCC")
        self.boton_limpiar.config(state="disabled", bg="#CCCCCC")

    def analizar(self):
        #Mostrar resultados
        if not self.contenido_programa:
            messagebox.showwarning(
                "Advertencia",
                "Debe cargar un archivo de código fuente.",
                parent=self.root2
            )
            return

        compilador = self.compilador_path
        
        if not compilador or not os.path.isfile(compilador):
            messagebox.showerror(
                "Error",
                f"No se encontró compilador en:\n{compilador}",
                parent=self.root2
            )
            return

        ruta_c = self.contenido_programa

        try:
            # Ejecutar desde el directorio del compilador
            # para que encuentre la estructura src/persistencia/txt
            directorio_ejecucion = os.path.dirname(compilador)
            cmd = [compilador, ruta_c]

            proc = subprocess.run(
                cmd,
                cwd=directorio_ejecucion,
                capture_output=True,
                text=True,
                check=False
            )

            salida = (proc.stdout or "") + (proc.stderr or "")

            if proc.returncode != 0:
                win = Toplevel(self.root2)
                win.title("Error en ejecución del compilador")
                txt = scrolledtext.ScrolledText(
                    win,
                    font=("Consolas", 10),
                    width=120,
                    height=30
                )
                txt.pack(fill="both", expand=True)
                txt.insert(
                    "1.0",
                    f"Comando:\n{' '.join(cmd)}\n\n"
                    f"Directorio: {directorio_ejecucion}\n\n"
                    f"Salida:\n{salida}"
                )
                txt.config(state="disabled")
                messagebox.showerror(
                    "Error",
                    "El compilador devolvió un error.",
                    parent=self.root2
                )
                return

            messagebox.showinfo(
                "Éxito",
                "Compilación finalizada correctamente.",
                parent=self.root2
            )
            
            self.mostrar_archivos_txt()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Error al ejecutar compilador:\n{e}",
                parent=self.root2
            )

    def mostrar_archivos_txt(self):
        # Muestra los 4 archivos generados por el compilador, tokens, traduccion, errores, simbolos
        compilador_dir = Path(self.compilador_path).parent
        txt_base_dir = compilador_dir / "src" / "persistencia" / "txt"

        archivos = {
            "tokens.txt": txt_base_dir / "tokens.txt",
            "traduccion.txt": txt_base_dir / "traduccion.txt",
            "errores.txt": txt_base_dir / "errores.txt",
            "simbolos.txt": txt_base_dir / "simbolos.txt",
        }

        win = Toplevel(self.root2)
        win.title("Resultados - Archivos generados")
        win.geometry("1200x800")

        frame = tk.Frame(win, bg=COLOR_FONDO)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        i = 0
        for nombre, path in archivos.items():
            r = i // 2
            c = i % 2
            
            sub = tk.Frame(frame, relief="groove", bd=2, bg="white")
            sub.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
            frame.rowconfigure(r, weight=1)
            frame.columnconfigure(c, weight=1)

            lbl = tk.Label(
                sub,
                text=nombre,
                bg=COLOR_HEADER,
                fg=COLOR_TEXTO_BLANCO,
                font=("Montserrat", 11, "bold"),
                pady=8
            )
            lbl.pack(fill="x")

            txt = scrolledtext.ScrolledText(
                sub,
                font=("Consolas", 9),
                wrap="word",
                bg="#FFFFFF",
                fg="#333333"
            )
            txt.pack(fill="both", expand=True, padx=5, pady=5)

            try:
                if path.exists():
                    with open(path, "r", encoding="utf-8") as f:
                        contenido = f.read()
                    contenido = contenido or "(Archivo vacío)"
                else:
                    contenido = f"No encontrado:\n{path}"
            except Exception as e:
                contenido = f"Error al leer:\n{e}"

            txt.insert("1.0", contenido)
            txt.config(state="disabled")

            i += 1