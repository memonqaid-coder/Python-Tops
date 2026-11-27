class demo:
    __id=10
    def set(self, id):
        self.__id=id
    def get(self):
        print(self.__id)
d=demo()
d.set(20)
d.get()