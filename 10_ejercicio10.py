class Rectangulo:

  def __init__(self,base,altura):
    self.base=base
    self.altura=altura

  def area (self):
       return self.base*self.altura
  
  def perimetro(self):
       return 2*(self.base+self.altura)
    
a=int(input("ingrese numero"))
b=int(input("ingrese numero"))

rectangulo1 = Rectangulo(a,b)


print(rectangulo1.base)
print(rectangulo1.altura)
print(rectangulo1.area())
print(rectangulo1.perimetro())

