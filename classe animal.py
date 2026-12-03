class Animal:
    def __init__(self, nome):
        self._nome = nome


    def get_nome(self):
        return self._nome


    def emitir_som(self):
        return "..."




class Cachorro(Animal):  # herda de Animal
    def __init__(self, nome, raca):
        super().__init__(nome)  # chama __init__ da superclasse
        self._raca = raca


    def get_raca(self):
        return self._raca


    def emitir_som(self):  # sobrescreve o método
        return "Au au!"




dog = Cachorro("Rex", "Labrador")
print(dog.get_nome())    # Rex (herdado)
print(dog.emitir_som())  # Au au! (sobrescrito)

