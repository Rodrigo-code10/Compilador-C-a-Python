import tkinter as tk
from tkinter import ttk
import tkinter.font as tkfont

def EstiloTabla(tree):
    style = ttk.Style()
    style.theme_use("default")

    style.configure("Treeview",                      #Filas en la tabla
                    background="#F5F7FA",  
                    foreground="#232D4D",  
                    rowheight=25,
                    fieldbackground="#F5F7FA",
                    font=("Segoe UI", 12),
                    bordercolor="#232D4D",         #Color de las líneas
                    relief="solid")
    
    style.configure("Treeview.Heading",              #Encabezado
                    background="#0C2D57",
                    foreground="#FFFFFF",
                    font=("Segoe UI", 13, "bold"))
    
    style.map("Treeview.Heading",                    #Al pasar por el encabezado
            background=[('active', "#0C2D57")],
            foreground=[('active', "#FFFFFF")])

    style.map("Treeview",                             #Al pasar por el contenido
            background=[('selected', "#5475D4")],
            foreground=[('selected', "#FFFFFF")])

#Contenido completo
def create_tooltip(tree):
    tooltip=tk.Toplevel(tree)
    tooltip.withdraw()
    tooltip.overrideredirect(True)
    label = tk.Label(tooltip, text="", justify="left",
                    background="#FFFFE0", relief="solid", borderwidth=1,
                    wraplength=400)  #Se ajusta texto
    label.pack(ipadx=5, ipady=5)

    font = tkfont.Font(font=ttk.Style().lookup("Treeview", "font"))

    def show_tooltip(event):
        item=tree.identify_row(event.y)
        column=tree.identify_column(event.x)
        if item and column:
            col_index = int(column.replace("#", "")) - 1 
            values = tree.item(item, "values")
            if col_index < len(values):
                text = str(values[col_index])
                # Medimos ancho del texto
                anchoTexto = font.measure(text)
                # Ancho de la columna
                anchoColumna=tree.column(tree["columns"][col_index], width=None)
                if anchoTexto>anchoColumna:
                    label.config(text=text)
                    # Evitar que el tooltip se salga de la pantalla
                    x=min(event.x_root+10,tree.winfo_screenwidth()-300)
                    y=min(event.y_root+10,tree.winfo_screenheight()-100)
                    tooltip.geometry(f"+{x}+{y}")
                    tooltip.deiconify()
                else:
                    tooltip.withdraw()
        else:
            tooltip.withdraw()

    def hide_tooltip(event):
        tooltip.withdraw()

    tree.bind("<Motion>", show_tooltip)
    tree.bind("<Leave>", hide_tooltip)
    tree.bind("<Button-1>", lambda e: tooltip.withdraw())

##################################  LEXICO  #########################################

# Tabla de Tokens
def tabla_tokens(frame_padre):
    columns=("#linea", "Lexema", "Token")
    tree=ttk.Treeview(frame_padre, columns=columns, show="headings")

    tree.heading("#linea", text="#Linea")
    tree.heading("Lexema", text="Lexema")
    tree.heading("Token", text="Token")

    tree.column("#linea", width=60, anchor="center")
    tree.column("Lexema", width=180, anchor="center")
    tree.column("Token", width=180, anchor="center")

    EstiloTabla(tree)
    tree.pack(fill="both", expand=True)
    create_tooltip(tree)
    return tree

# Tabla de Símbolos
def tabla_simbolos(frame_padre):
    columns=("#Id", "Nombre del Identificador")
    tree=ttk.Treeview(frame_padre, columns=columns, show="headings")

    tree.heading("#Id", text="#Num")
    tree.heading("Nombre del Identificador", text="Nombre del Identificador")

    tree.column("#Id", width=60, anchor="center")
    tree.column("Nombre del Identificador", width=200, anchor="center")

    EstiloTabla(tree)
    tree.pack(fill="both", expand=True)
    create_tooltip(tree)
    return tree

# Tabla de Errores
def tabla_errores(frame_padre):
    columns=("#linea", "Descripción del error")
    tree = ttk.Treeview(frame_padre, columns=columns, show="headings")

    tree.heading("#linea", text="#Linea")
    tree.heading("Descripción del error", text="Descripción del error")

    tree.column("#linea", width=60, anchor="center")
    tree.column("Descripción del error", width=250, anchor="center")

    EstiloTabla(tree)
    tree.pack(fill="both", expand=True)
    create_tooltip(tree)
    return tree


def dibuja_tablas(root):
    win=tk.Toplevel(root)
    win.title("Resultados del análisis léxico")
    win.geometry("650x450")
    style=ttk.Style()
    style.theme_use("default")

    style.configure("TNotebook.Tab",
                    background="#0C2D57",
                    foreground="#FFFFFF", 
                    font=("Segoe UI", 15, "bold"))
    
    style.map("TNotebook.Tab",
            background=[("active","#1D64C0"), ("selected","#3852A0")],
            foreground=[("active","#FFFFFF"), ("selected","#FFFFFF")])


    notebook=ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    frame_tokens=tk.Frame(notebook)
    notebook.add(frame_tokens, text="Tokens")
    tree_tokens=tabla_tokens(frame_tokens)

    frame_simbolos=tk.Frame(notebook)
    notebook.add(frame_simbolos, text="Símbolos")
    tree_simbolos=tabla_simbolos(frame_simbolos)

    frame_errores=tk.Frame(notebook)
    notebook.add(frame_errores, text="Errores")
    tree_errores=tabla_errores(frame_errores)

    return tree_tokens, tree_simbolos, tree_errores


#####################   SINTACTICO   #######################################################

def tabla_primeros(frame_padre):
    columns=("NoTerminal", "Primeros")
    tree=ttk.Treeview(frame_padre, columns=columns, show="headings")

    tree.heading("NoTerminal", text="No Terminal")
    tree.heading("Primeros", text="Primeros")

    tree.column("NoTerminal", width=120, anchor="center")
    tree.column("Primeros", width=300, anchor="center")

    EstiloTabla(tree)
    tree.pack(fill="both", expand=True)
    create_tooltip(tree)
    return tree

def tabla_siguientes(frame_padre):
    columns=("NoTerminal", "Siguientes")
    tree=ttk.Treeview(frame_padre, columns=columns, show="headings")

    tree.heading("NoTerminal", text="No Terminal")
    tree.heading("Siguientes", text="Siguientes")

    tree.column("NoTerminal", width=120, anchor="center")
    tree.column("Siguientes", width=300, anchor="center")

    EstiloTabla(tree)
    tree.pack(fill="both", expand=True)
    create_tooltip(tree)
    return tree

def dibuja_tablas_PrimeroSiguientes(root, primeros, siguientes):
    win=tk.Toplevel(root)
    win.title("Conjuntos Primeros y Siguientes")
    win.geometry("600x400")
    style=ttk.Style()
    style.theme_use("default")

    style.configure("TNotebook.Tab",
                    background="#0C2D57",
                    foreground="#FFFFFF", 
                    font=("Segoe UI", 14, "bold"))
    
    style.map("TNotebook.Tab",
            background=[("active","#1D64C0"), ("selected","#3852A0")],
            foreground=[("active","#FFFFFF"), ("selected","#FFFFFF")])

    notebook=ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    # Pestaña Primeros
    frame_primeros=tk.Frame(notebook)
    notebook.add(frame_primeros, text="Primeros")
    tree_primeros=tabla_primeros(frame_primeros)

    for nt, conj in primeros.items():
        tree_primeros.insert("", "end", values=(nt, " ".join(conj)))

    # Pestaña Siguientes
    frame_siguientes=tk.Frame(notebook)
    notebook.add(frame_siguientes, text="Siguientes")
    tree_siguientes=tabla_siguientes(frame_siguientes)

    for nt, conj in siguientes.items():
        tree_siguientes.insert("", "end", values=(nt, " ".join(conj)))

    return tree_primeros, tree_siguientes


def dibuja_tablas_ColeccionCanonica(root, trazos):
    ventana=tk.Toplevel(root)
    ventana.title("Colección Canónica (Trazos)")
    ventana.geometry("1000x700")  # Ventana más grande
    ventana.configure(bg="#f0f0f0")
    
    frame_principal=tk.Frame(ventana, bg="#f0f0f0")
    frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    titulo=tk.Label(
        frame_principal, 
        text="Colección Canónica",
        font=("Segoe UI", 16, "bold"),
        bg="#f0f0f0",
        fg="#2c3e50"
    )
    titulo.pack(pady=(0, 15))
    
    frame_tabla=tk.Frame(frame_principal, relief=tk.RIDGE, borderwidth=2, bg="white")
    frame_tabla.pack(fill=tk.BOTH, expand=True)
    
    frame_canvas=tk.Frame(frame_tabla, bg="white")
    frame_canvas.pack(fill=tk.BOTH, expand=True)
    
    #Canvas y scrollbars
    canvas=tk.Canvas(frame_canvas, bg="white", borderwidth=0, highlightthickness=0)
    scrollbar_y=tk.Scrollbar(frame_canvas, orient="vertical", command=canvas.yview)
    scrollbar_x=tk.Scrollbar(frame_canvas, orient="horizontal", command=canvas.xview)
    canvas.grid(row=0, column=0, sticky="nsew")   
    scrollbar_y.grid(row=0, column=1, sticky="ns")
    scrollbar_x.grid(row=1, column=0, sticky="ew") 

    frame_canvas.grid_rowconfigure(0, weight=1)
    frame_canvas.grid_columnconfigure(0, weight=1)
    
    frame_scroll=tk.Frame(canvas, bg="white")
    canvas_window=canvas.create_window((0, 0), window=frame_scroll, anchor="nw")
    
    # Configuración de scroll
    canvas.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
    
    def configure_scroll_region(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig(canvas_window, width=canvas.winfo_width()) #Todo el tamaño
    
    frame_scroll.bind("<Configure>", configure_scroll_region)
    
    def on_canvas_configure(event):
        canvas.itemconfig(canvas_window, width=canvas.winfo_width())
    
    canvas.bind("<Configure>", on_canvas_configure)
    
    frame_header=tk.Frame(frame_scroll, bg="#34495e")
    frame_header.pack(fill=tk.X, padx=2, pady=2)
    
    tk.Label(frame_header,
            text="Operación / Traza",
            font=("Segoe UI", 11, "bold"),
            bg="#34495e",
            fg="white",
            anchor="w").pack(fill=tk.X, expand=True, padx=15, pady=8)
    
    for i, traza in enumerate(trazos, 1):
        traza = traza.strip()
        if not traza:
            continue
        
        # Alternar colores de fila
        bg_color = "#ecf0f1" if i % 2 == 0 else "white"
        
        # Determinar el color según el tipo de operación
        if traza.startswith("cerradura"):
            fg_color="#2980b9"
            font_weight="bold"
        elif traza.startswith("lr_a"):
            fg_color="#27ae60"
            font_weight="bold"
        elif traza.startswith("I") and "=" in traza:
            fg_color="#d35400"
            font_weight="bold"
        elif traza.startswith("  "):
            fg_color="#7f8c8d"
            font_weight="normal"
            traza="    " + traza.strip()
        else:
            fg_color="#2c3e50"
            font_weight="normal"
        
        frame_fila=tk.Frame(frame_scroll, bg=bg_color)
        frame_fila.pack(fill=tk.X, padx=2)
        
        label=tk.Label(frame_fila,
                text=traza,
                font=("Consolas", 10, font_weight),  
                bg=bg_color,
                fg=fg_color,
                anchor="w",
                justify=tk.LEFT,
                wraplength=950) 
        label.pack(fill=tk.X, expand=True, padx=15, pady=5)
        
        def update_wrap_length(event, lbl=label):
            lbl.configure(wraplength=event.width-30)  
        
        label.bind("<Configure>", update_wrap_length)

    btn_cerrar=tk.Button(
        frame_principal,
        text="Cerrar",
        font=("Segoe UI", 11, "bold"),
        bg="#e74c3c",
        fg="white",
        activebackground="#c0392b",
        relief=tk.RAISED,
        borderwidth=2,
        padx=30,
        pady=8,
        cursor="hand2",
        command=ventana.destroy
    )
    btn_cerrar.pack(pady=(10, 0))

    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    canvas.bind_all("<MouseWheel>", _on_mousewheel)
    # Hacer la ventana redimensionable
    ventana.minsize(800, 600)


def dibuja_tabla_LR(root, tabla_lr, terminales, no_terminales, producciones, mostrar_cerrar=True):
    if isinstance(root, (tk.Tk, tk.Toplevel)):
        ventana = tk.Toplevel(root)
        ventana.title("Tabla de Análisis Sintáctico LR")
        ventana.geometry("1200x700")
        ventana.configure(bg="#f0f0f0")
    else:
        ventana = root

    frame_principal = tk.Frame(ventana, bg="#f0f0f0")
    frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    tk.Label(
        frame_principal,
        text="Tabla de Análisis Sintáctico LR",
        font=("Segoe UI", 16, "bold"),
        bg="#f0f0f0",
        fg="#2c3e50"
    ).pack(pady=(0, 10))

    terminales_ordenados = sorted([t for t in terminales if t != "$"]) + ["$"]
    no_terminales_ordenados = sorted([nt for nt in no_terminales if not nt.endswith("'")])
    columnas = ["Estado"] + terminales_ordenados + no_terminales_ordenados

    frame_tabla = tk.Frame(frame_principal)
    frame_tabla.pack(fill=tk.BOTH, expand=True)

    tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=20)
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    vsb = ttk.Scrollbar(frame_principal, orient="vertical", command=tree.yview)
    vsb.pack(side=tk.RIGHT, fill=tk.Y)
    hsb = ttk.Scrollbar(frame_principal, orient="horizontal", command=tree.xview)
    hsb.pack(fill=tk.X)
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    for col in columnas:
        ancho = 100 if col != "Estado" else 60
        tree.heading(col, text=col, anchor="center")
        tree.column(col, anchor="center", width=ancho, stretch=False)

    for estado_num in sorted(tabla_lr.keys()):
        fila = [f"I{estado_num}"]
        for simbolo in terminales_ordenados + no_terminales_ordenados:
            acciones = tabla_lr[estado_num].get(simbolo, [])
            valor = " ".join(acciones) if acciones else ""
            fila.append(valor)
        tree.insert("", tk.END, values=fila)

    if mostrar_cerrar:
        tk.Button(
            frame_principal,
            text="Cerrar",
            font=("Segoe UI", 11, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            relief=tk.RAISED,
            borderwidth=2,
            padx=30,
            pady=8,
            cursor="hand2",
            command=ventana.destroy
        ).pack(pady=(10, 0))

    if isinstance(ventana, (tk.Tk, tk.Toplevel)):
        ventana.minsize(1000, 600)

#Algortimo Sintactico
def dibuja_tabla_Algortimo_Sintactico(root, trazos,mostrar_cerrar=True):
    if isinstance(root, (tk.Tk, tk.Toplevel)):
        ventana = tk.Toplevel(root)
        ventana.title("Algoritmo Sintáctico")
        ventana.geometry("1200x700")
        ventana.configure(bg="#f0f0f0")
    else:
        ventana = root

    # Frame principal
    frame_principal=tk.Frame(ventana, bg="#f0f0f0")
    frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    # Título
    titulo=tk.Label(frame_principal,
                    text="Resultado del Analizador Sintáctico LR",
                    font=("Segoe UI", 16, "bold"),
                    bg="#f0f0f0",
                    fg="#2c3e50")
    titulo.pack(pady=(0, 10))

    #Treeview 
    style=ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview",
                    background="#ffffff",
                    foreground="#040404",
                    rowheight=30,
                    fieldbackground="#ffffff",
                    font=("Inconsolata", 11))
    style.map('Treeview', background=[('selected', '#3498db')], foreground=[('selected', "white")])
    style.configure("Treeview.Heading", font=("Roboto", 16, "bold"), background="#1639a1", foreground="white")
    style.map("Treeview.Heading",background=[("active", "#1639a1")],foreground=[("active", "white")])

    frame_tabla=tk.Frame(frame_principal, bg="#f0f0f0")
    frame_tabla.pack(fill=tk.BOTH, expand=True)

    columnas=("PILA", "ENTRADA", "SALIDA")
    tree=ttk.Treeview(frame_tabla, columns=columnas, show="headings")
    tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

    # Encabezados
    for col in columnas:
        tree.heading(col, text=col)
        tree.column(col, width=400, anchor="center")

    # Scrollbars
    scroll_y=ttk.Scrollbar(frame_tabla, orient="vertical", command=tree.yview)
    scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
    tree.configure(yscrollcommand=scroll_y.set)

    scroll_x = ttk.Scrollbar(frame_principal, orient="horizontal", command=tree.xview)
    scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
    tree.configure(xscrollcommand=scroll_x.set)

    tree.tag_configure("evenrow", background="#ffffff")
    tree.tag_configure("oddrow", background="#f2f2f2")
    tree.tag_configure("aceptar", foreground="#27ae60", font=("Inconsolata", 11, "bold"))
    tree.tag_configure("error", foreground="#bd2d13", font=("Inconsolata", 11, "bold"))

    # Insertar datos
    for i, paso in enumerate(trazos):
        pila=" ".join(map(str, paso['pila']))
        entrada=" ".join(map(str, paso['token']))
        accion=paso['accion']
        if isinstance(accion, list):
            accion="   ".join(accion)
        accion=accion.replace("->", "\u2192")

        # Elegir tag de fila
        if "aceptar" in str(accion).lower():
            fila_tag=("aceptar")
        elif "error" in str(accion).lower():
            fila_tag=("error")
        else:
            fila_tag=("evenrow",) if i%2 == 0 else("oddrow",)

        tree.insert("", tk.END, values=(pila, entrada, accion), tags=fila_tag)

    frame_botones=tk.Frame(frame_principal,bg="#f0f0f0")
    frame_botones.pack(fill=tk.X, pady=(10, 0))

    if mostrar_cerrar:
    # Botón cerrar
        btn_cerrar = tk.Button(frame_botones,
            text="Cerrar",
            font=("Segoe UI", 11, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            relief=tk.RAISED,
            borderwidth=2,
            padx=30,
            pady=8,
            cursor="hand2",
            command=ventana.destroy if isinstance(ventana, (tk.Tk, tk.Toplevel)) else root.destroy
        )
        btn_cerrar.pack(pady=(5, 0))

    if hasattr(ventana, "minsize"):
        ventana.minsize(1000, 600)


def dibuja_resultados_completos(root, tabla_lr, terminales, no_terminales, producciones, trazos, tokens,errores):
    win = tk.Toplevel(root)
    win.title("Resultados del Análisis Sintáctico")
    win.geometry("1200x700")
    win.configure(bg="#F5F7FA")  # Fondo general "suave"

    style=ttk.Style()
    style.theme_use("default")

    style.configure("TNotebook",
        background="#F5F7FA",
        borderwidth=0
    )

    style.configure("TNotebook.Tab",
        background="#0C2D57",
        foreground="#FFFFFF",
        font=("Segoe UI", 12, "bold"),
        padding=[20, 10],
        borderwidth=0
    )

    style.map("TNotebook.Tab",
        background=[
            ("active", "#1D64C0"),
            ("selected", "#3852A0")
        ],
        foreground=[
            ("active", "#FFFFFF"),
            ("selected", "#FFFFFF")
        ]
    )

    notebook=ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=20, pady=(20, 10))

    frame_lr=tk.Frame(notebook, bg="white")
    notebook.add(frame_lr, text="Tabla LR(0)")
    dibuja_tabla_LR(frame_lr, tabla_lr, terminales, no_terminales, producciones,mostrar_cerrar=False)

    frame_alg=tk.Frame(notebook, bg="white")
    notebook.add(frame_alg, text="Algoritmo Sintáctico")
    dibuja_tabla_Algortimo_Sintactico(frame_alg, trazos,mostrar_cerrar=False)

    frame_tokens=tk.Frame(notebook, bg="white")
    notebook.add(frame_tokens, text="Tira de Tokens")
    tree=tabla_tokens(frame_tokens)
    for linea, lexema, token in tokens:
        tree.insert("", "end", values=(linea, lexema, token))

    frame_errores = tk.Frame(notebook, bg="white")
    notebook.add(frame_errores, text="Errores")

    if errores:
        tree_errores=tabla_errores(frame_errores)
        for linea, error in errores:
            tree_errores.insert('', 'end', values=(linea, f"Error: {error} no definido"))
    else:
        label_sin_errores=tk.Label(frame_errores, text="No se encontraron errores léxicos.",
                                    bg="white", fg="green", font=("Segoe UI", 12, "bold"))
        label_sin_errores.pack(pady=30)


    btn_cerrar=tk.Button(
        win,
        text="Cerrar",
        bg="#e74c3c",
        fg="white",
        activebackground="#c0392b",
        font=("Segoe UI", 11, "bold"),
        relief="flat",
        padx=20,
        pady=8,
        cursor="hand2",
        command=win.destroy  # Cierra la ventana completa
    )
    btn_cerrar.pack(pady=(5, 15))

    return win

#####################   SEMANTICO   #######################################################

def dibuja_resultados_semanticos(root, tabla_lr, terminales, no_terminales,  producciones, trazos, tokens, errores, resultado_final=None):
    win = tk.Toplevel(root)
    win.title("Análisis sintáctico-semántico LR")
    win.geometry("1200x700")
    win.configure(bg="#F5F7FA")

    style = ttk.Style()
    style.theme_use("default")

    style.configure("TNotebook",
                background="#F5F7FA",
                borderwidth=0)

    style.configure("TNotebook.Tab",
                background="#0C2D57",
                foreground="#FFFFFF",
                font=("Segoe UI", 12, "bold"),
                padding=[20, 10],
                borderwidth=0)

    style.map("TNotebook.Tab",
            background=[("active", "#1D64C0"), ("selected", "#3852A0")],
            foreground=[("active", "#FFFFFF"), ("selected", "#FFFFFF")])

    notebook = ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=20, pady=(20, 10))

    frame_alg = tk.Frame(notebook, bg="white")
    notebook.add(frame_alg, text="Algoritmo Sintáctico-Semántico")
    
    # Título
    titulo = tk.Label(frame_alg,
                    text="Resultado del Analizador Sintáctico-Semántico LR",
                    font=("Segoe UI", 16, "bold"),
                    bg="white",
                    fg="#2c3e50")
    titulo.pack(pady=(10, 10))

    # Estilos para la tabla
    style.configure("Treeview",
                background="#ffffff",
                foreground="#040404",
                rowheight=35,
                fieldbackground="#ffffff",
                font=("Inconsolata", 11))
    style.map('Treeview', 
            background=[('selected', '#3498db')], 
            foreground=[('selected', "white")])
    style.configure("Treeview.Heading", 
                font=("Roboto", 14, "bold"), 
                background="#1639a1", 
                foreground="white")

    frame_tabla = tk.Frame(frame_alg, bg="white")
    frame_tabla.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    columnas = ("PILA", "ENTRADA", "SALIDA")
    tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
    tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

    tree.heading("PILA", text="PILA")
    tree.column("PILA", width=400, anchor="w")
    
    tree.heading("ENTRADA", text="ENTRADA")
    tree.column("ENTRADA", width=250, anchor="center")
    
    tree.heading("SALIDA", text="SALIDA")
    tree.column("SALIDA", width=450, anchor="w")

    scroll_y = ttk.Scrollbar(frame_tabla, orient="vertical", command=tree.yview)
    scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
    tree.configure(yscrollcommand=scroll_y.set)

    scroll_x = ttk.Scrollbar(frame_alg, orient="horizontal", command=tree.xview)
    scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
    tree.configure(xscrollcommand=scroll_x.set)

    tree.tag_configure("evenrow", background="#ffffff")
    tree.tag_configure("oddrow", background="#f2f2f2")
    tree.tag_configure("aceptar", foreground="#27ae60", font=("Inconsolata", 11, "bold"))

    for i, paso in enumerate(trazos):
        pila = " ".join(map(str, paso['pila']))
        entrada = " ".join(map(str, paso['token']))
        accion = paso['accion']
        
        if isinstance(accion, list):
            accion_str = "  ".join(accion)
        else:
            accion_str = str(accion)
        
        accion_str = accion_str.replace("->", "→")

        if "aceptar" in accion_str.lower():
            fila_tag = ("aceptar",)
        else:
            fila_tag = ("evenrow",) if i % 2 == 0 else ("oddrow",)

        tree.insert("", tk.END, 
                values=(pila, entrada, accion_str), 
                tags=fila_tag)

    # Tabla LR(0)
    frame_lr = tk.Frame(notebook, bg="white")
    notebook.add(frame_lr, text="Tabla LR(0)")
    dibuja_tabla_LR(frame_lr, tabla_lr, terminales, no_terminales, producciones, mostrar_cerrar=False)

    # Botón regresar
    btn_regresar = tk.Button(win,
                            text="Regresar",
                            bg="#e74c3c",
                            fg="white",
                            activebackground="#c0392b",
                            font=("Segoe UI", 11, "bold"),
                            relief="flat",
                            padx=20,
                            pady=8,
                            cursor="hand2",
                            command=win.destroy)
    btn_regresar.pack(pady=(5, 15))

    return win

    #ANALIZADOR SEMÁNTICO FINAL
def dibuja_resultados_semantico_final(root, tabla_lr, terminales, no_terminales, 
                                    producciones, trazos, tokens, errores, 
                                    codigo_python, codigo_c):

    win = tk.Toplevel(root)
    win.title("Analizador Semántico LR - Proyecto Final")
    win.geometry("1400x800")
    win.configure(bg="#F5F7FA")

    style = ttk.Style()
    style.theme_use("default")

    style.configure("TNotebook",
                background="#F5F7FA",
                borderwidth=0)

    style.configure("TNotebook.Tab",
                background="#0C2D57",
                foreground="#FFFFFF",
                font=("Segoe UI", 11, "bold"),
                padding=[15, 8],
                borderwidth=0)

    style.map("TNotebook.Tab",
            background=[("active", "#1D64C0"), ("selected", "#3852A0")],
            foreground=[("active", "#FFFFFF"), ("selected", "#FFFFFF")])

    notebook = ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=20, pady=(20, 10))

    # CÓDIGO FUENTE C
    frame_fuente = tk.Frame(notebook, bg="white")
    notebook.add(frame_fuente, text="Programa Fuente (C)")
    
    lbl_fuente = tk.Label(frame_fuente, text="CÓDIGO FUENTE EN C",
                        bg="#0C2D57", fg="white",
                        font=("Segoe UI", 12, "bold"), pady=8)
    lbl_fuente.pack(fill="x")
    
    text_fuente = tk.Text(frame_fuente, font=("Consolas", 10),
                        wrap="word", bg="#f9f9f9", fg="#2c3e50")
    text_fuente.pack(fill="both", expand=True, padx=10, pady=10)
    text_fuente.insert("1.0", codigo_c)
    text_fuente.config(state="disabled")

    # CÓDIGO OBJETO PYTHON
    frame_python = tk.Frame(notebook, bg="white")
    notebook.add(frame_python, text="Código Objeto (Python)")
    
    lbl_python = tk.Label(frame_python, text="CÓDIGO TRADUCIDO A PYTHON",
                        bg="#2c3e50", fg="white",
                        font=("Segoe UI", 12, "bold"), pady=8)
    lbl_python.pack(fill="x")
    
    text_python = tk.Text(frame_python, font=("Consolas", 10),
                        wrap="word", bg="white", fg="#2c3e50")
    text_python.pack(fill="both", expand=True, padx=10, pady=10)
    text_python.insert("1.0", codigo_python if codigo_python else "# No se generó código")
    text_python.config(state="disabled")
    

    # ANÁLISIS SEMÁNTICO LR 
    frame_analisis = tk.Frame(notebook, bg="white")
    notebook.add(frame_analisis, text="Análisis Semántico LR")
    
    titulo_analisis = tk.Label(frame_analisis,
                            text="Análisis Sintáctico-Semántico LR",
                            font=("Segoe UI", 14, "bold"),
                            bg="white", fg="#2c3e50")
    titulo_analisis.pack(pady=(10, 10))

    frame_tabla_an = tk.Frame(frame_analisis, bg="white")
    frame_tabla_an.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    columnas_an = ("PILA", "ENTRADA", "SALIDA")
    tree_an = ttk.Treeview(frame_tabla_an, columns=columnas_an, show="headings")
    tree_an.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

    tree_an.heading("PILA", text="PILA")
    tree_an.column("PILA", width=350, anchor="w")
    tree_an.heading("ENTRADA", text="ENTRADA")
    tree_an.column("ENTRADA", width=200, anchor="center")
    tree_an.heading("SALIDA", text="SALIDA")
    tree_an.column("SALIDA", width=400, anchor="w")

    scroll_y_an = ttk.Scrollbar(frame_tabla_an, orient="vertical", command=tree_an.yview)
    scroll_y_an.pack(side=tk.RIGHT, fill=tk.Y)
    tree_an.configure(yscrollcommand=scroll_y_an.set)

    for i, paso in enumerate(trazos):
        pila = " ".join(map(str, paso['pila']))
        entrada = " ".join(map(str, paso['token']))
        accion = paso['accion']
        if isinstance(accion, list):
            accion = "  ".join(accion)
        tree_an.insert("", tk.END, values=(pila, entrada, str(accion)))

    # TIRA DE TOKENS
    frame_tokens_f = tk.Frame(notebook, bg="white")
    notebook.add(frame_tokens_f, text="Tira de Tokens")
    tree_tokens_f = tabla_tokens(frame_tokens_f)
    for linea, lexema, token in tokens:
        tree_tokens_f.insert("", "end", values=(linea, lexema, token))

    # TABLA DE SÍMBOLOS
    frame_simbolos_f = tk.Frame(notebook, bg="white")
    notebook.add(frame_simbolos_f, text="Tabla de Símbolos")
    tree_simbolos_f = tabla_simbolos(frame_simbolos_f)
    # Extraer símbolos únicos de tokens
    simbolos_unicos = set()
    for linea, lexema, token in tokens:
        if token.startswith('id'):
            simbolos_unicos.add(lexema)
    for i, simbolo in enumerate(sorted(simbolos_unicos), 1):
        tree_simbolos_f.insert("", "end", values=(i, simbolo))

    # TABLA DE ERRORES 
    frame_errores_f = tk.Frame(notebook, bg="white")
    notebook.add(frame_errores_f, text="Errores")
    if errores:
        tree_errores_f = tabla_errores(frame_errores_f)
        for linea, error in errores:
            tree_errores_f.insert('', 'end', values=(linea, f"Error: {error}"))
    else:
        label_ok = tk.Label(frame_errores_f, text="✓ Sin errores léxicos",
                        bg="white", fg="green", font=("Segoe UI", 14, "bold"))
        label_ok.pack(pady=50)

    # TABLA LR 
    frame_lr_f = tk.Frame(notebook, bg="white")
    notebook.add(frame_lr_f, text="Tabla LR(0)")
    dibuja_tabla_LR(frame_lr_f, tabla_lr, terminales, no_terminales, 
                producciones, mostrar_cerrar=False)

    # Botón cerrar
    btn_cerrar = tk.Button(win, text="Cerrar", bg="#e74c3c", fg="white",
                        font=("Segoe UI", 11, "bold"),
                        command=win.destroy)
    btn_cerrar.pack(pady=(5, 15))

    return win