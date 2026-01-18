class A:
  def abc(self,a,b):
    self.a=a 
    self.b=b
    return self.a+self.b

result=A()
print(result.abc(3,4))