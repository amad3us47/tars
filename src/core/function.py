import numpy as np

class Variable:
    def __init__(self,data):
        self.data = data

class Function:
    def __call__(self,input):
        x=input.data
        y=self.forward(x)
        output=Variable(y)
        return output

    def forward(self,x):
        raise NotImplementedError()

class Square(Function):
    def forward(self,x):
        return x ** 2

class Exp(Function):
    def forward(self,x):
        return np.exp(x)

"""
import numpy as np
data=np.array(1.0)
x=Variable(data)  // x is not data but holds the data and its a Variable instance 
print(x)
"""
"""
x=Variable(np.array(10))
f=Square()
y=f(x)
print(type(y))
print(y.data)
"""

A=Square()
B=Exp()
C=Square()

x=Variable(np.array(0.5))
a=A(x)
b=B(a)
y=C(b)
print(y.data)

