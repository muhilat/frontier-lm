import random

from micrograd import Value
x = Value(2.0); y = Value(-3.0); z = Value(4.0)
e = x * y 
d = e + x
L = d * z
L.backward()
print(x.grad, y.grad, z.grad)

a = Value(3.0)
b = a * a
b.backward()
print(a.grad)

p = Value(3.0)
q = p + p
q.backward()
print(p.grad)

from micrograd import Value, Neuron
random.seed(0)          # needs: import random
n = Neuron(3)
out = n([1.0, -2.0, 0.5])
print(out, len(n.parameters()))

from micrograd import Value, Neuron, Layer, MLP
model = MLP(3, [4, 4, 1])
print(model([2.0, 3.0, -1.0]), len(model.parameters()))