import math

def num_deriv(f, x, h=1e-6):
    # return the slope estimate (f(x+h) - f(x-h)) / (2h)
    return (f(x+h) - f(x-h)) / (2*h)

class Value:
    def __init__(self, data, _children=(), _ops=''):
        self.data = data
        self.grad = 0.0
        self._prev = set(_children)
        self._op = _ops
        self._backward = lambda: None

    def __repr__(self):
        return f"Value(data={self.data})"

    def __add__(self, other):
        out = Value(self.data + other.data, (self, other), '+')
        def _backward():
            self.grad += out.grad
            other.grad += out.grad
        out._backward = _backward
        return out
    
    def __mul__(self, other):
        out = Value(self.data * other.data, (self, other), '*')
        def _backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = _backward
        return out

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,), 'tanh')
        def _backward():
            self.grad += (1-t**2) * out.grad
        out._backward = _backward
        return out

a = Value(2.0)
b = Value(-3.0)
c = Value(6.5)
f = Value(-2.0)
e = a * b
d = e + c
n = d.tanh()
L = n * f
print(e, d, L)
print(d._op)
print(len(d._prev))
print(a._prev)

L.grad = 1.0
L._backward()
n._backward()
d._backward()
e._backward()
print(a.grad, b.grad, c.grad, f.grad)

def L_of_a(x):
    a = Value(x)
    b = Value(-3.0)
    c = Value(6.5)
    f = Value(-2.0)
    e = a * b
    d = e + c
    n = d.tanh()
    L = n * f
    return L.data

def L_of_b(x):
    a = Value(2.0)
    b = Value(x)
    c = Value(6.5)
    f = Value(-2.0)
    e = a * b
    d = e + c
    n = d.tanh()
    L = n * f
    return L.data

def L_of_c(x):
    a = Value(2.0)
    b = Value(-3.0)
    c = Value(x)
    f = Value(-2.0)
    e = a * b
    d = e + c
    n = d.tanh()
    L = n * f
    return L.data

def L_of_f(x):
    a = Value(2.0)
    b = Value(-3.0)
    c = Value(6.5)
    f = Value(x)
    e = a * b
    d = e + c
    n = d.tanh()
    L = n * f
    return L.data

numeric = num_deriv(L_of_a, 2.0)
print(a.grad, numeric, abs(a.grad - numeric))
numeric = num_deriv(L_of_b, -3.0)
print(b.grad, numeric, abs(b.grad - numeric))
numeric = num_deriv(L_of_c, 6.5)
print(c.grad, numeric, abs(c.grad - numeric))
numeric = num_deriv(L_of_f, -2.0)
print(f.grad, numeric, abs(f.grad - numeric))

x = Value(0.5)
y = x.tanh()
y.grad = 1.0
y._backward()
print(y, x.grad)