import numpy as np
from . import autograd

class Tensor():
    def __init__(self, data, requires_grad=False):
        self.data = np.asarray(data, dtype=np.float64)
        self.grad = None
        self.requires_grad = bool(requires_grad)
        self._creator = None

    @staticmethod
    def _ensure_tensor(obj):
        if not isinstance(obj, Tensor):
            obj = Tensor(obj, requires_grad=False)
        return obj

    def __add__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Add.apply(self, obj)
    def __radd__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Add.apply(obj, self)
    def __sub__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Sub.apply(self, obj)
    def __rsub__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Sub.apply(obj, self)
    def __mul__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Mul.apply(self, obj)    
    def __rmul__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Mul.apply(obj, self)
    def __truediv__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Div.apply(self, obj)    
    def __rtruediv__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Div.apply(obj, self)
    def __pow__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Pow.apply(self, obj)
    def __rpow__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Pow.apply(obj, self)
    def __neg__(self):
        return autograd.Neg.apply(self)
    def __matmul__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Matmul.apply(self, obj)
    def __rmatmul__(self, obj):
        obj = Tensor._ensure_tensor(obj)
        return autograd.Matmul.apply(obj, self)
    
    def reshape(self, *shape):
        if len(shape) == 1 and isinstance(shape[0], (tuple, list)):
            shape = tuple(shape[0])

        return autograd.Reshape.apply(self, new_shape=shape)
    def transpose(self, *axes):
        if len(axes) == 0:
            axes = None
        elif len(axes) == 1 and isinstance(axes[0], (tuple, list)):
            axes = tuple(axes[0])
        else:
            axes = tuple(axes)
        return autograd.Transpose.apply(self, axes=axes)
    @property
    def T(self):
        return self.transpose()
    def sum(self, axis=None, keepdims=False):
        return autograd.Sum.apply(self, axis=axis, keepdims=keepdims)
    def mean(self, axis=None, keepdims=False):
        return autograd.Mean.apply(self, axis=axis, keepdims=keepdims)
    def exp(self):
        return autograd.Exp.apply(self)
    def log(self):
        return autograd.Log.apply(self)
    def relu(self):
        return autograd.ReLU.apply(self)
    def sigmoid(self):
        return autograd.Sigmoid.apply(self)
    def softmax(self, axis=-1):
        return autograd.Softmax.apply(self, axis=axis)

    def backward(self, grad=None):
        # initiate grad
        if grad is None:
            if self.data.size != 1:
                raise RuntimeError("grad must be specified for non-scalar tensors.")
            grad = np.ones_like(self.data)
        else:
            grad = np.asarray(grad, dtype=self.data.dtype)
            if grad.shape != self.data.shape:
                raise RuntimeError(f"grad shape {grad.shape} does not match tensor shape {self.data.shape}.")
        self.grad = grad

        # topological sort
        visited = set()
        topo_order = []
        def build_topo(node):
            if node in visited:
                return
            visited.add(node)
            if node._creator is not None:
                for parent in node._creator.inputs:
                    build_topo(parent)
            topo_order.append(node)

        build_topo(self)

        # backpropagation
        topo_order.reverse()
        for node in topo_order:
            if node._creator is None:
                continue
            grads = node._creator.backward(node._creator.ctx, node.grad)
            for input_tensor, grad in zip(node._creator.inputs, grads):
                if not input_tensor.requires_grad:
                    continue
                if grad is None:
                    continue
                if input_tensor.grad is None:
                    input_tensor.grad = np.zeros_like(input_tensor.data)
                if grad.shape != input_tensor.data.shape:
                    raise RuntimeError(f"Gradient shape mismatch: expected {input_tensor.data.shape}, got {grad.shape}")    
                input_tensor.grad += grad

    def zero_grad(self):
        self.grad = None

    def detach(self):
        obj = Tensor(self.data, requires_grad=False)
        return obj
 