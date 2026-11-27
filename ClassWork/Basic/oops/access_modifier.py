class sample:
    id=10
    _name="qaid"
    __email="qaid@example.com"
    def display(self):
        print(self.id, self._name, self.__email)

s=sample()
print(dir(s))
s.id=20
s._name="ali"
s.__email="ali@example.com"
s.display()