class operaciones:

  def __init__(self,num1,num2):
    self.num1=num1
    self.num2=num2

  def mayor_o_igual (self):
       return self.num1>=self.num2
  
  def menor_o_igual(self):
       return 2*(self.num1<=self.num2)
  
class operaciones_avanzadas(operaciones):


    def __init__(self,num1,num2,multiplicacion):
        super().__init__(num1,num2)
        self.multiplicacion=multiplicacion

        


        