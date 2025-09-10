import tkinter as tk
from PIL import Image, ImageTk  # importado desde la bach propio de python 3


class Graficos:

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Titulo programa principal")
        self.ventana.geometry("500x400")
       #aqui se instancia la clase sobre la cual se ejecutaran todos sus metodos
        self.menu()


        tk.Label(
            self.ventana,
            text="Descripcion del programa",
            font=("Georgia", 12, "italic"),
            justify="center"
        ).pack(pady=50)

        self.ventana.mainloop()

    def menu(self):

        barra = tk.Menu(self.ventana)
        opciones = tk.Menu(barra, tearoff=0)
        opciones.add_command(label="Opcion 1", command=self.sub_ventana1)
        opciones.add_command(label="Opcion 2", command=self.sub_ventana2)
        opciones.add_command(label="Opcion 3", command=self.sub_ventana3)
        opciones.add_command(label="Opcion 4", command=self.sub_ventana4)
        opciones.add_separator()
        opciones.add_command(label="Salir", command=self.ventana.quit) #Para salir
        barra.add_cascade(label="Menu Opciones", menu=opciones, font=("Arial", 12, "underline"))
        self.ventana.config(menu=barra)

    def sub_ventana1(self):
        print("Se abrió la ventana 1")
        ventana_primaria = tk.Toplevel(self.ventana)
        ventana_primaria.title("Titulo Ventana 1")  # esta ventana es la secundaria sobre la cual se trabaja
        ventana_primaria.geometry("500x400")
        frame_ventana1= tk.Frame(ventana_primaria, bg="#000000", padx=100, pady=200)
        frame_ventana1.pack()

    def sub_ventana2(self):
        print("Se abrió la ventana 2")
        ventana_secundaria = tk.Toplevel(self.ventana)
        ventana_secundaria.title("Titulo Ventana 2")
        ventana_secundaria.geometry("500x400")
        frame_ventana2 = tk.Frame(ventana_secundaria, bg="#000000", padx=10, pady=10)
        frame_ventana2.pack()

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
