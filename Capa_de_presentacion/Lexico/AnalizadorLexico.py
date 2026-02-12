import tkinter as tk
import subprocess
from tkinter import filedialog, scrolledtext,messagebox, Toplevel
import sys
from pathlib import Path
import os
import re
import csv

sys.path.insert(0,str(Path(__file__).parent.parent))
from Capa_de_presentacion.Tablas import dibuja_tablas
from Capa_de_persistencia.Analizador_Lexico.LexicoAFD import Analizador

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
        self.root2.title("Analizador Lexico")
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
        titulo=tk.Label(encabezado, text="🛠 Analizador Lexico",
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


class AnalizadorLexico(Base):  # Nueva ventana para el analizador léxico
    def __init__(self,root,iconos):
        self.iconos=iconos
        self.root2=tk.Toplevel(root)
        self.root2.title("Analizador Léxico")
        self.root2.geometry("950x600")
        self.root2.configure(bg=COLOR_FONDO)

        self.menu()
        self.boton_regresar(self.root2, None, self.iconos)

    def menu(self):
        frame_menu=tk.Frame(self.root2, bg=COLOR_FONDO)
        frame_menu.pack(padx=30, pady=30, fill="x")
        lbl_seleccione=tk.Label(frame_menu, text="Seleccione la accion hacer:",
                                bg=COLOR_FONDO, fg=COLOR_HEADER, font=("Montserrat", 18))
        lbl_seleccione.grid(row=0, column=0, sticky="w", padx=(0, 20), pady=10)

        opciones=[
            ("Analizador Lexico con AFD", self.iniciar_LexicoAFD, self.iconos.get("AFD")),
            ("Analizador Lexico con Flex", self.iniciar_LexicoFlex, self.iconos.get("Flex"))
        ]

        for col, (texto, comando, icono) in enumerate(opciones):
            frame_opcion=tk.Frame(frame_menu, bg=COLOR_FONDO, relief="ridge", bd=1)
            frame_opcion.grid(row=1, column=col, padx=10, pady=80, sticky="nsew")

            boton=tk.Button(
                frame_opcion,
                text=texto,
                image=icono,
                compound="top",
                command=comando,
                bg=COLOR_BOTON,
                fg=COLOR_TEXTO_BLANCO,
                font=("Montserrat", 14),
                relief="flat",
                padx=10, pady=15
            )
            boton.pack(expand=True, fill="both")
            boton.bind("<Enter>", self.on_enter)
            boton.bind("<Leave>", self.on_leave)

        for i in range(2):
            frame_menu.grid_columnconfigure(i, weight=1, uniform="equal")
        
    def iniciar_LexicoAFD(self):
        self.root2.withdraw()
        AnalizadorLexicoAFD(self.root2,self.iconos)

    def iniciar_LexicoFlex(self):
        self.root2.withdraw()
        AnalizadorFlex(self.root2,self.iconos)


class AnalizadorLexicoAFD(Base):
    def analizar(self):
        contenido=self.area_texto.get("1.0", tk.END)
        lex=Analizador()
        lex.analizar(contenido)
        tree_tokens, tree_simbolos, tree_errores=dibuja_tablas(self.root2)

        for t in lex.TiraTokens:
            linea, lexema, token=t
            tree_tokens.insert('', 'end', value=(linea, lexema, token))

        for idx, s in enumerate(lex.simbolos, start=1):
            tree_simbolos.insert('', 'end', value=(idx, s))

        for linea, error in lex.errores:
            tree_errores.insert('', 'end', value=(linea, f"Error: {error} no definido"))

        self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

class AnalizadorFlex(Base):

    def analizar(self):
        workdir=Path(__file__).parent.parent.parent  
        self.compilar_desde_cmd(workdir)
        tree_tokens, tree_simbolos, tree_errores=dibuja_tablas(self.root2)

        # Llenar tablas desde los archivos generados por el analizador.exe
        self._llenar_tree_desde_archivo(
            tree_tokens, os.path.join(workdir,"Capa_de_persistencia/Analizador_Lexico/Flex/Recursos/tiraTokens.txt"))
        self._llenar_tree_desde_archivo(
            tree_simbolos, os.path.join(workdir,"Capa_de_persistencia/Analizador_Lexico/Flex/Recursos/simbolos.txt"))
        self._llenar_tree_desde_archivo(
            tree_errores, os.path.join(workdir,"Capa_de_persistencia/Analizador_Lexico/Flex/Recursos/errores.txt"))

        self.boton_limpiar.config(state="normal", bg=COLOR_BOTON)

    def compilar_desde_cmd(self, WORKDIR):
        """
        Ejecuta en CMD (Windows) los pasos:
        1) flex lexico.l
        2) gcc lex.yy.c -o analizador.exe
        3) analizador.exe
        """

        # Define rutas
        flex_dir=os.path.join(WORKDIR, "Capa_de_persistencia/Analizador_Lexico/Flex")
        recursos_dir=os.path.join(flex_dir, "Recursos")

        def run_cmd(cmd, cwd, err_msg=None, retry_on=None):
            try:
                return subprocess.run(cmd, cwd=cwd,check=True, capture_output=True, text=True)
            except subprocess.CalledProcessError as e:
                salida=(e.stderr or "") + (e.stdout or "")
                if retry_on and any(token in salida.lower() for token in retry_on):
                    return None
                win=Toplevel(self.root2)
                win.title("Error en compilación/ejecución")
                txt=scrolledtext.ScrolledText(win, font=("Consolas", 11), width=110, height=30)
                txt.pack(fill="both", expand=True)
                txt.insert("1.0", f"Comando fallido:\n{' '.join(cmd)}\n\nSalida:\n\n{salida}")
                txt.config(state="disabled")
                messagebox.showerror("Error", err_msg or "Ocurrió un error durante la compilación/ejecución.", parent=self.root2)
                raise

        # Flex
        run_cmd(["flex", "lexico.l"], cwd=flex_dir, err_msg="Error al ejecutar Flex (lexico.l).")

        origen=os.path.join(flex_dir, "lex.yy.c")
        destino=os.path.join(recursos_dir,"lex.yy.c")
        if os.path.exists(origen):
            os.replace(origen, destino)

        # gcc
        cmd_gcc=["gcc", destino, "-o", os.path.join(recursos_dir, "analizador.exe"),"-lfl"]
        result=run_cmd(cmd_gcc, cwd=WORKDIR, err_msg="Error al compilar con GCC.", retry_on=["cannot find -lfl", "undefined reference to `yywrap`"])

        if result is None:
            cmd_gcc=["gcc", destino,"-o", os.path.join(recursos_dir, "analizador.exe")]
            run_cmd(cmd_gcc, cwd=WORKDIR, err_msg="Error al compilar con GCC.")

        # Ejecutar analizador con archivo seleccionado
        ruta_fuente=self.entry_ruta.get()
        if not ruta_fuente:
            messagebox.showwarning("Aviso", "No se seleccionó archivo para analizar.", parent=self.root2)
            return

        run_cmd([os.path.join(recursos_dir, "analizador.exe"), ruta_fuente], cwd=recursos_dir,err_msg=f"Error al ejecutar analizador.exe con {ruta_fuente}.")

        messagebox.showinfo("Éxito", f"Compilación y ejecución finalizadas.\nArchivo analizado: {ruta_fuente}", parent=self.root2)
        self.boton_analizar.config(state="normal", bg=COLOR_BOTON)

    def _llenar_tree_desde_archivo(self, tree, path, debug=False):
        try:
            with open(path, "r", encoding="utf-8") as f:
                for line_no, raw in enumerate(f, 1):
                    line=raw.rstrip("\n\r")
                    if not line.strip():
                        continue
                    parts=None

                    # Probar  respetando comillas
                    for delim in ("\t",):
                        try:
                            reader=csv.reader([line], delimiter=delim, quotechar='"', skipinitialspace=True)
                            candidate=next(reader)
                            if len(candidate) > 1:
                                parts=candidate
                                break
                        except Exception:
                            pass

                    # Split por espacios pero conservando textos entrecomillados
                    if parts is None:
                        parts=re.findall(r'"[^"]*"|\'[^\']*\'|\S+', line)

                    parts=[p.strip() for p in parts if p is not None and p.strip() != ""]

                    cols=tree["columns"] if "columns" in tree.keys() else ()
                    ncols=len(cols) if cols else 0
                    if ncols:
                        values=tuple(parts+[""] * (ncols-len(parts))) if len(parts) < ncols else tuple(parts[:ncols])
                    else:
                        values=tuple(parts)

                    if debug:
                        print(f"[DEBUG] línea {line_no}: raw={raw!r}")
                        print(f"[DEBUG] línea {line_no}: parts={parts!r} -> values={values!r}")

                    tree.insert("", "end", values=values)
        except FileNotFoundError:
            return