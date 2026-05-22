class operaciones:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def suma (self):
        return self.num1+self.num2
    def resta (self):
         return self.num1-self.num2
    def multiplicacion (self):
         return self.num1*self.num2
    def division (self):
         return self.num1/self.num2
    

    Operaciones= operaciones (10,2)
    print(Operaciones.num1)
    print(Operaciones.num2)
    print(Operaciones.suma())
    print(Operaciones.resta())
    print(Operaciones.multiplicacion())
    print(Operaciones.division())

    

