from cloudinit.handlers.jinja_template import JUndefinedError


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
    def recibir_calificacion(self, objeto_calificacion, prom):
        self.puntajes  = objeto_calificacion #Se envia al diccionario
        self.promedio = self.promedio + prom #Se guarda el promedio y se va sumando según reciba calificaciones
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
    def __init__(self, codigo, nombre, especialidad, cultura, proyeccion, entrevista):
        super().__init__(codigo, nombre, especialidad)
        self.__cultura_general = cultura
        self.__proyeccion = proyeccion
        self.__entrevista = entrevista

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

class Concurso:

    def __init__(self):
        self.diccionario_candidatas = {}
        self.diccionario_jueces = {}


    def existe_candidata(self, id_candidata):
        if id_candidata in self.diccionario_candidatas:
            return True
        else:
            return False
    def existe_juez(self, id_juez):
        if id_juez in self.diccionario_jueces:
            return True
        else:
            return False
    def inscribir_candidata(self,id_candidata , nombre, edad, institucion, municipio ):
        candidata_tmp = Candidata(id_candidata, nombre, edad, institucion, municipio) #creada la candidata se guarda
        self.diccionario_candidatas[id_candidata] = candidata_tmp #Se añade al archivo
        print('Candidata inscrita con exito')

    def ingresar_juez(self, id_juez, nombre, especialidad):
        juez_tmp = Jurado(id_juez, nombre, especialidad)
        self.diccionario_jueces[id_juez] = juez_tmp #se añade el juez que acaban de ingresar
        print('Juez creado con exito')

    def calificar(self, id_candidata, id_juez, puntos_cultura, puntos_proyeccion, puntos_entrevista):
        calificacion_tmp = Calificacion(id_juez, self.diccionario_jueces[id_juez].get_nombre(), self.diccionario_jueces[id_juez].get_especialidad(), puntos_cultura, puntos_proyeccion, puntos_entrevista)
        #Este objeto creado de tipo calificacion se enviara al diccionario de puntajes de candidatas y se debe modificar
        self.diccionario_candidatas[id_candidata].recibir_calificacion(calificacion_tmp, calificacion_tmp.get_promedio())

    def ranking(self):
        pass



