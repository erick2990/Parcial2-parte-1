import tkinter as tk
import Actividad
from PIL import Image, ImageTk  # importado desde la bach propio de python 3


class Graficos:

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Elección Señorita Quetzaltenango")
        self.ventana.geometry("500x400")
        self.dinamica = Actividad.Concurso()
       #aqui se instancia la clase sobre la cual se ejecutaran todos sus metodos
        self.menu()


        tk.Label(
            self.ventana,
            text="BIENVENIDO A LA GESTIÓN DEL CONCURSO: \nSEÑORITA QUETZALTENANGO \n2025-2026",
            font=("Georgia", 12, "italic"),
            justify="center"
        ).pack(pady=50)

        self.ventana.mainloop()

    def menu(self):

        barra = tk.Menu(self.ventana)
        opciones = tk.Menu(barra, tearoff=0)
        opciones.add_command(label="Ingresar Candidata", command=self.sub_ventana1)
        opciones.add_command(label="Ingresar Juez", command=self.sub_ventana2)
        opciones.add_command(label="Calificar Candidata", command=self.sub_ventana3)
        opciones.add_command(label="Ranking", command=self.sub_ventana4)
        opciones.add_separator()
        opciones.add_command(label="Salir", command=self.ventana.quit) #Para salir
        barra.add_cascade(label="Menu Opciones", menu=opciones, font=("Arial", 12, "underline"))
        self.ventana.config(menu=barra)

    def sub_ventana1(self):
        print("Se abrió la ventana 1")
        ventana_primaria = tk.Toplevel(self.ventana)
        ventana_primaria.title("Titulo Ventana 1")  # esta ventana es la secundaria sobre la cual se trabaja
        ventana_primaria.geometry("350x325")
        ventana_primaria.config(bg="black")
        frame_ventana1= tk.Frame(ventana_primaria, bg="#000000", padx=10, pady=10)
        frame_ventana1.pack()
        aviso =tk.Label(frame_ventana1)
        id_texto = tk.Label(frame_ventana1, text="ID: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        id_texto.grid(row=1, column=0)
        id_entrada = tk.Entry(frame_ventana1)
        id_entrada.grid(row=1, column=8)
        nombre_texto = tk.Label(frame_ventana1, text="Nombre: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        nombre_texto.grid(row=2, column=0)
        nombre_entrada = tk.Entry(frame_ventana1)
        nombre_entrada.grid(row=2, column=8)
        edad_texto = tk.Label(frame_ventana1, text="Edad: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        edad_texto.grid(row=3, column=0)
        edad_entrada = tk.Entry(frame_ventana1)
        edad_entrada.grid(row=3, column=8)
        insituto_texto = tk.Label(frame_ventana1, text = "Insitituto: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        insituto_texto.grid(row=4, column=0)
        instituto_entrada = tk.Entry(frame_ventana1)
        instituto_entrada.grid(row=4, column=8)
        municipio_texto = tk.Label(frame_ventana1, text= "Municipio: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        municipio_texto.grid(row=5, column=0)
        municipio_entrada = tk.Entry(frame_ventana1)
        municipio_entrada.grid(row=5, column=8)
        def guardar():
            print("aqui se guardan los datos y se resetea todo")
            id_candidata = id_entrada.get()
            nombre = nombre_entrada.get()
            edad = edad_entrada.get()
            instituto = instituto_entrada.get()
            municipio = municipio_entrada.get()
            self.dinamica.inscribir_candidata(id_candidata, nombre, edad, instituto, municipio)
            aviso.config(text="Guardada con exito!!", font=("Arial", 12, "bold"), bg="black", fg="red")
            aviso.grid(row=10, column=0)

        boton_guardar = tk.Button(frame_ventana1, text="GUARDAR", command= guardar ,font=("Arial", 12, "bold"))
        boton_guardar.grid(row=9, column=8, pady=10)

        def limpiar():
            print('limpiando espacios')
            id_entrada.delete(0, tk.END)
            nombre_entrada.delete(0, tk.END)
            edad_entrada.delete(0, tk.END)
            instituto_entrada.delete(0, tk.END)
            municipio_entrada.delete(0, tk.END)
            aviso.config(text="")

        boton_nueva = tk.Button(frame_ventana1, text="Nuevo Registro", command=limpiar ,font=("Arial", 12, "bold"))
        boton_nueva.grid(row=9, column=0, pady=10)

    def sub_ventana2(self):
        print("Se abrió la ventana 2")
        ventana_secundaria = tk.Toplevel(self.ventana)
        ventana_secundaria.title("Titulo Ventana 2")
        ventana_secundaria.geometry("350x325")
        ventana_secundaria.config(bg="black")
        frame_ventana2 = tk.Frame(ventana_secundaria, bg="#000000", padx=10, pady=10)
        frame_ventana2.pack()
        aviso = tk.Label(frame_ventana2)
        id_texto = tk.Label(frame_ventana2, text="ID: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        id_texto.grid(row=1, column=0)
        id_entrada = tk.Entry(frame_ventana2)
        id_entrada.grid(row=1, column=8)
        nombre_texto = tk.Label(frame_ventana2, text="Nombre: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        nombre_texto.grid(row=2, column=0)
        nombre_entrada= tk.Entry(frame_ventana2)
        nombre_entrada.grid(row=2, column=8)
        especialiad_texto = tk.Label(frame_ventana2, text="Especialidad: ", font=("Arial", 12, "bold"), bg="black", fg="white")
        especialiad_texto.grid(row=3, column=0)
        especialidad_entrada = tk.Entry(frame_ventana2)
        especialidad_entrada.grid(row=3, column=8)

        def guardar():
            print("aqui se guardan los datos y se resetea todo")
            id_juez = id_entrada.get()
            nombre = nombre_entrada.get()
            especialidad = especialidad_entrada.get()
            self.dinamica.ingresar_juez(id_juez, nombre, especialidad)
            aviso.config(text="Datos guardados con exito!!", font=("Arial", 12, "bold"), bg="black", fg="red")
            aviso.grid(row=10, column=0)

        boton_guardar = tk.Button(frame_ventana2, text="GUARDAR", command=guardar, font=("Arial", 12, "bold"))
        boton_guardar.grid(row=9, column=8, pady=10)

        def limpiar():
            print('limpiando espacios')
            id_entrada.delete(0, tk.END)
            nombre_entrada.delete(0, tk.END)
            especialidad_entrada.delete(0, tk.END)
            aviso.config(text="")

        boton_nueva = tk.Button(frame_ventana2, text="Nuevo Registro", command=limpiar, font=("Arial", 12, "bold"))
        boton_nueva.grid(row=9, column=0, pady=10)


    def sub_ventana3(self):
        print("Se abrió la ventana 3")
        ventana_tercera = tk.Toplevel(self.ventana)
        ventana_tercera.title("Titulo ventana 3")
        ventana_tercera.geometry("500x400")
        frame_ventana3 = tk.Frame(ventana_tercera, bg="#000000", padx=10, pady=10)
        frame_ventana3.pack()


    def sub_ventana4(self):
        print("Se abrió la ventana 4")
        ventana_cuarta = tk.Toplevel(self.ventana)
        ventana_cuarta.title("Titulo ventana 4")
        ventana_cuarta.geometry("500x400")
        frame_ventana4 = tk.Frame(ventana_cuarta, bg="#000000", padx=10, pady=10)
        frame_ventana4.pack()


if __name__ == "__main__":
    Graficos()
