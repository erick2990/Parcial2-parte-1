class Candidata:
    def __init__(self, codigo, nombre, edad, institucion, municipio):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__edad = edad
        self.__institucion = institucion
        self.__municipio = municipio
        self.puntajes = {}
        self.promedio = 0

    def get_codigo(self):
        return self.__codigo
    def get_nombre(self):
        return self.__nombre
    def get_edad(self):
        return self.__edad
    def get_institucion(self):
        return self.__institucion
    def get_municipio(self):
        return self.__municipio
    def recibir_calificacion(self, objeto_calificacion, promedio):
        self.puntajes  = objeto_calificacion
        self.promedio = promedio
    def retorno_calificacion(self):
        return self.puntajes #regresa el diccionario para que se imprima en la parte grafica

    def __str__(self):
        return f"Codigo: {self.get_codigo()} | Nombre: {self.get_nombre()} | Edad: {self.get_edad()} | Institución: {self.get_institucion()} | Municipio: {self.get_municipio()}"


class Jurado:
    def __init__(self, codigo, nombre, especialidad):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__especialidad = especialidad

    def get_codigo(self):
        return self.__codigo
    def get_nombre(self):
        return self.__nombre
    def get_especialdiad(self):
        return self.__especialidad

    def __str__(self):
        return f"Codigo: {self.get_codigo()} | Nombre: {self.get_nombre()} | Código: {self.get_codigo()}"

class Calificacion(Jurado):
    def __init__(self, codigo, nombre, especialidad):
        super().__init__(codigo, nombre, especialidad)
        self.__cultura_general = 0
        self.__proyeccion = 0
        self.__entrevista = 0

    def get_puntos_c(self):
        return self.__cultura_general
    def get_proyeccion(self):
        return self.__proyeccion
    def get_entrevista(self):
        return self.__entrevista
    def get_promedio(self):
        return (self.get_puntos_c() + self.get_proyeccion() + self.get_entrevista())/3
    #calcula el promedio y lo retorna
    def __str__(self):
        return f"Cultura General: {self.get_puntos_c()} | Proyección: {self.get_proyeccion()} | Entrevista: {self.get_entrevista()}"


