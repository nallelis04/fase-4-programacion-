class Cliente:

    def __init__(self, nombre, documento, telefono):
        if nombre == "":
            raise ValueError("El nombre no puede estar vacío")

        if documento == "":
            raise ValueError("El documento es obligatorio")

        self.__nombre = nombre
        self.__documento = documento
        self.__telefono = telefono

    def get_nombre(self):
        return self.__nombre

    def mostrar_datos(self):
        return f"Cliente: {self.__nombre} - Documento: {self.__documento}"