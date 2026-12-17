import math
import random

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
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), '+')
        def _backward():
            self.grad += out.grad
            other.grad += out.grad
        out._backward = _backward
        return out
    
    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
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

    def backward(self):
        topo = []
        visited = set()
        def build(v):
            if v not in visited:
                visited.add(v)
                for child in v._prev:      # blank 1: the node's inputs
                    build(child)          # blank 2
                topo.append(v)          # blank 3: added AFTER its inputs
        build(self)
        self.grad = 1.0                   # blank 4: dL/dL
        for node in reversed(topo):
            node._backward()

    def __rmul__(self, other):
        return self * other

    def __radd__(self, other):
        return self + other
    
    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)
        
    def __pow__(self, n):          # n is a plain number like 2
        out = Value(self.data ** n, (self,), f'**{n}')
        def _backward():
            self.grad += n *(self.data ** (n-1)) * out.grad
        out._backward = _backward
        return out
    
class Neuron:
    def __init__(self, nin):            # nin = number of inputs
        self.w = [Value(random.uniform(-1, 1)) for _ in range(nin)]
        self.b = Value(random.uniform(-1, 1))

    def __call__(self, x):              # lets you write n(x)
        act = self.b
        for wi, xi in zip(self.w, x):
            act = act + wi * xi        # blank 1
        return act.tanh()           # blank 2

    def parameters(self):
        return self.w + [self.b]    # blank 3: all the Values we'll train

class Layer:
    def __init__(self, nin, nout):
        self.neurons = [Neuron(nin) for _ in range(nout)]
    def __call__(self, x):
        outs = [n(x) for n in self.neurons]          # blank 1
        return outs[0] if len(outs) == 1 else outs
    def parameters(self):
        return [p for n in self.neurons for p in n.parameters()]

class MLP:
    def __init__(self, nin, nouts):                    # e.g. MLP(3, [4, 4, 1])
        sizes = [nin] + nouts
        self.layers = [Layer(sizes[i], sizes[i+1]) for i in range(len(nouts))]   # blank 2
    def __call__(self, x):
        for layer in self.layers:
            x = layer(x)                               # blank 3
        return x
    def parameters(self):
        return [p for layer in self.layers for p in layer.parameters()]   # blank 4