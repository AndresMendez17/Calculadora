import tkinter as tk

# 1. Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Mi Calculadora")
ventana.geometry("300x400")
ventana.configure(bg="#000000") # Fondo oscuro como las apps modernas

# 2. Pantalla de texto donde se verán los números
pantalla = tk.Entry(ventana, font=("Arial", 24), bg="#e7f0ef", fg="white", justify="right", bd=0, insertbackground="white")
pantalla.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=20)

# 3. Contenedor especial para organizar los botones en cuadrícula
contenedor_botones = tk.Frame(ventana, bg="#FFFFFF")
contenedor_botones.pack(fill="both", expand=True, padx=10, pady=5)

# 4. Creación de botones usando GRID (Filas y Columnas)
# Fila 0 de la cuadrícula
btn7 = tk.Button(contenedor_botones, text="7", font=("Arial", 14), bg="#3b3b3b", fg="white", bd=0)
btn7.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)

btn8 = tk.Button(contenedor_botones, text="8", font=("Arial", 14), bg="#3b3b3b", fg="white", bd=0)
btn8.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)

btn9 = tk.Button(contenedor_botones, text="9", font=("Arial", 14), bg="#3b3b3b", fg="white", bd=0)
btn9.grid(row=0, column=2, sticky="nsew", padx=2, pady=2)

btn_div = tk.Button(contenedor_botones, text="/", font=("Arial", 14), bg="#323232", fg="#00ffff", bd=0)
btn_div.grid(row=0, column=3, sticky="nsew", padx=2, pady=2)

# Configurar las columnas para que se estiren al tamaño de la ventana
for i in range(4):
    contenedor_botones.columnconfigure(i, weight=1)
contenedor_botones.rowconfigure(0, weight=1)

ventana.mainloop()

