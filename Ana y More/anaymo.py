import sqlite3
conn=sqlite3.connect("ana_y_more.db")
cursor=conn.cursor()

from tkinter import *
from tkinter import messagebox
import sqlite3

ventana = Tk()
ventana.title = ("Ejercicio completo con tkinter| Profe: Luis ")
ventana.geometry("400x450")
ventana.config(bd=25)

numero1 = StringVar()
numero2 = StringVar()
numero3 = StringVar()
resultado = StringVar()
numero1.set("")
numero2.set("")
numero3.set("")

def guardar_resultado_en_db(res):
#cursor.execute("INSERT INTO resultados (resultado) VALUES (?)", (res,))
#conexion.commit()

def sumar():
    Try: 
        res = float(numero1.get()) + float(numero2.get()) + float(numero3.get()):
    resultado.set(res):
    Guardar_resultado_en_db(res)
    mostrarResultado() 
except: messagebox.showerror("Error", "Introduce bien los datos"):
        numero1.set("")
        numero2.set("")
        numero3.set("")

def restar():
    try: res = float(numero1.get()) - float(numero2.get()) - float(numero3.get())
        resultado.set(res)
        guardar_resultado_en_db(res)
        mostrarResultado()
    except: messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
         numero2.set("")
        numero3.set("")

    def multiplicar():
        try: res = float(numero1.get()) * float(numero2.get()) * float(numero3.get())
        resultado.set(res)
        guardar_resultado_en_db(res)
        mostrarResultado()
        except: messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

    def dividir():
        try: res = float(numero1.get()) / float(numero2.get()) / float(numero3.get())
        resultado.set(res)
        guardar_resultado_en_db(res)
        mostrarResultado()
        except: messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

    def mostrarResultado():
        messagebox.showinfo("Resultado", f"El resultado de la operación es: {resultado.get()}")

    def listar_registros():
        cursor.execute("SELECT * FROM resultados")
        registros = cursor.fetchall()
        texto = ""
        for r in registros:
        texto = texto + "ID: " + str(r[0]) + " Resultado: " + str(r[1]) + "\n"
        if texto == "":
        texto = "No hay resultados guardados."
        messagebox.showinfo("Registros guardados", texto)

    marco = Frame(ventana, width=250, height=250)
    marco.config(
    padx=15,
    pady=15,
    bd=5,
    relief=SOLID
)
    marco.pack(side=TOP, anchor=CENTER)
    marco.pack_propagate(False)

Label(marco, text="Primer número: ").pack()
Entry(marco, textvariable=numero1, justify="center").pack()
Label(marco, text="Segundo número: ").pack()
Entry(marco, textvariable=numero2,justify="center").pack()
Label(marco, text="Tercer número: ").pack()
Entry(marco, textvariable=numero3,justify="center").pack()
Label(marco, text="").pack()

Button(marco, text="Sumar", command=sumar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Restar", command=restar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Multiplicar", command=multiplicar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Dividir", command=dividir).pack(side="left", fill=X, expand=YES)

Label(ventana, text="").pack()
Button(ventana, text="Listar registros", command=listar_registros).pack()

ventana.mainloop()