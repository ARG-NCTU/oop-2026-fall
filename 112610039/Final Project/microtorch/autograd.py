from abc import ABC, abstractmethod

import numpy as np



class Context:
    def __init__(self):
        self.data = []

    def save_for_backward(self, *items):
        self.data = list(items)

    @property
    def saved_tensors(self):
        return tuple(self.data)


class Function(ABC):
    @classmethod
    def apply(cls, *args, **kwargs):
        from .tensor import Tensor
        
        ctx = Context()

        tensor_inputs = []
        for arg in args:
            if isinstance(arg, Tensor):
                tensor_inputs.append(arg)
            else:
                tensor_inputs.append(Tensor(arg, requires_grad=False))

        out_requires_grad = any(t.requires_grad for t in tensor_inputs)
        ctx.requires_grad = [t.requires_grad for t in tensor_inputs]

        raw_arrays = [arg.data for arg in tensor_inputs]
        out_data = cls.forward(ctx, *raw_arrays, **kwargs)

        out_tensor = Tensor(out_data, out_requires_grad)

        if out_requires_grad:
            op = cls()
            op.ctx = ctx
            op.inputs = tensor_inputs
            out_tensor._creator = op

        return out_tensor
    
    @staticmethod
    @abstractmethod
    def forward(ctx, *args, **kwargs):
        pass

    @staticmethod
    @abstractmethod
    def backward(ctx, grad):
        pass

def unbroadcast(grad, target_shape):
    if target_shape == ():
        return np.array(grad.sum(), dtype=grad.dtype)

    while grad.ndim > len(target_shape):
        grad = grad.sum(axis=0)

    for i in range(len(target_shape)):
        if target_shape[i] == 1 and grad.shape[i] > 1:
            grad = grad.sum(axis=i, keepdims=True)

    return grad

class Add(Function):
    @staticmethod
    def forward(ctx, X, Y):
        ctx.Xshape = X.shape
        ctx.Yshape = Y.shape
        output = X + Y
        return output

    @staticmethod
    def backward(ctx, grad):
        Xgrad = unbroadcast(grad, ctx.Xshape)
        Ygrad = unbroadcast(grad, ctx.Yshape)
        return (Xgrad, Ygrad)

class Sub(Function):
    @staticmethod
    def forward(ctx, X, Y):
        ctx.Xshape = X.shape
        ctx.Yshape = Y.shape
        output = X - Y
        return output

    @staticmethod
    def backward(ctx, grad):
        Xgrad = unbroadcast(grad, ctx.Xshape)
        Ygrad = unbroadcast(-grad, ctx.Yshape)
        return (Xgrad, Ygrad)

class Mul(Function):
    @staticmethod
    def forward(ctx, X, Y):
        ctx.save_for_backward(X, Y)
        output = X * Y
        return output

    @staticmethod
    def backward(ctx, grad):
        (X, Y) = ctx.saved_tensors
        Xgrad = unbroadcast(grad * Y, X.shape)
        Ygrad = unbroadcast(grad * X, Y.shape)
        return (Xgrad, Ygrad)

class Div(Function):
    @staticmethod
    def forward(ctx, X, Y):
        ctx.save_for_backward(X, Y)
        output = X / Y
        return output

    @staticmethod
    def backward(ctx, grad):
        (X, Y) = ctx.saved_tensors
        Xgrad = unbroadcast(grad / Y, X.shape)
        Ygrad = unbroadcast(-grad * X / (Y * Y), Y.shape)
        return (Xgrad, Ygrad)

class Pow(Function):
    @staticmethod
    def forward(ctx, X, Y):
        ctx.save_for_backward(X, Y)
        output = X ** Y
        return output

    @staticmethod
    def backward(ctx, grad):
        (X, Y) = ctx.saved_tensors
        Xgrad = unbroadcast(grad * Y * (X ** (Y-1)), X.shape)
        if ctx.requires_grad[1]:
            Ygrad = unbroadcast(grad * (X ** Y) * np.log(X), Y.shape)
        else:
            Ygrad = None
        return (Xgrad, Ygrad)

class Neg(Function):
    @staticmethod
    def forward(ctx, X):
        output = -X
        return output

    @staticmethod
    def backward(ctx, grad):
        Xgrad = -grad
        return (Xgrad, )

class Matmul(Function):
    @staticmethod
    def forward(ctx, X, Y):
        ctx.save_for_backward(X, Y)
        output = X @ Y
        return output

    @staticmethod
    def backward(ctx, grad):
        (X, Y) = ctx.saved_tensors
        Xgrad = unbroadcast(grad @ np.swapaxes(Y, -1, -2), X.shape)
        Ygrad = unbroadcast(np.swapaxes(X, -1, -2) @ grad, Y.shape)
        return (Xgrad, Ygrad)

class Transpose(Function):
    @staticmethod
    def forward(ctx, X, axes=None):
        if axes is None:
            if X.ndim < 2:
                axes = tuple(range(X.ndim))
            else:
                axes = list(range(X.ndim))
                axes[-1], axes[-2] = axes[-2], axes[-1]
                axes = tuple(axes)

        ctx.axes = axes
        output = np.transpose(X, axes)
        return output

    @staticmethod
    def backward(ctx, grad):
        axes = ctx.axes
        inv_axes = np.argsort(axes)
        Xgrad = np.transpose(grad, inv_axes)
        return (Xgrad, )

class Reshape(Function):
    @staticmethod
    def forward(ctx, X, new_shape):
        ctx.Xshape = X.shape
        output = X.reshape(new_shape)
        return output

    @staticmethod
    def backward(ctx, grad):
        Xshape = ctx.Xshape
        Xgrad = grad.reshape(Xshape)
        return (Xgrad, )

class Sum(Function):
    @staticmethod
    def forward(ctx, X, axis=None, keepdims=False):
        ctx.axes = axis
        ctx.keepdims = keepdims
        ctx.Xshape = X.shape
        output = X.sum(axis=axis, keepdims=keepdims)
        return output

    @staticmethod
    def backward(ctx, grad):
        axis = ctx.axes
        keepdims = ctx.keepdims
        Xshape = ctx.Xshape
        if axis is not None and not keepdims:
            grad = np.expand_dims(grad, axis)
        Xgrad = np.broadcast_to(grad, Xshape)
        return (Xgrad, )

class Mean(Function):
    @staticmethod
    def forward(ctx, X, axis=None, keepdims=False):
        ctx.axes = axis
        ctx.keepdims = keepdims
        ctx.Xshape = X.shape
        Z = X.sum(axis=axis, keepdims=keepdims)
        N = X.size / Z.size
        output = Z / N
        return output

    @staticmethod
    def backward(ctx, grad):
        axis = ctx.axes
        keepdims = ctx.keepdims
        Xshape = ctx.Xshape
        if axis is not None and not keepdims:
            grad = np.expand_dims(grad, axis)
        Xgrad = np.broadcast_to(grad, Xshape)
        N = Xgrad.size / grad.size
        Xgrad = Xgrad / N
        return (Xgrad, )

class Exp(Function):
    @staticmethod
    def forward(ctx, X):
        output = np.exp(X)
        ctx.save_for_backward(output)
        return output

    @staticmethod
    def backward(ctx, grad):
        (Z, ) = ctx.saved_tensors
        Xgrad = grad * Z
        return (Xgrad, )

class Log(Function):
    @staticmethod
    def forward(ctx, X):
        ctx.save_for_backward(X)
        output = np.log(X)
        return output

    @staticmethod
    def backward(ctx, grad):
        (X, ) = ctx.saved_tensors
        Xgrad = grad / X
        return (Xgrad, )

class ReLU(Function):
    @staticmethod
    def forward(ctx, X):
        ctx.save_for_backward(X)
        output = np.maximum(0, X)
        return output

    @staticmethod
    def backward(ctx, grad):
        (X, ) = ctx.saved_tensors
        Xgrad = grad * (X > 0)
        return (Xgrad, )

class Sigmoid(Function):
    @staticmethod
    def forward(ctx, X):
        exp = np.exp(-X)
        output = 1 / (1 + exp)
        ctx.save_for_backward(output)
        return output

    @staticmethod
    def backward(ctx, grad):
        (Z, ) = ctx.saved_tensors
        Xgrad = grad * Z * (1 - Z)
        return (Xgrad, )

class Softmax(Function):
    @staticmethod
    def forward(ctx, X, axis=-1):
        ctx.axis = axis
        X = X - X.max(axis=axis, keepdims=True)
        e = np.exp(X)
        output = e / e.sum(axis=axis, keepdims=True)
        ctx.save_for_backward(output)
        return output

    @staticmethod
    def backward(ctx, grad):
        axis = ctx.axis
        (Z, ) = ctx.saved_tensors
        Xgrad = Z * (grad - (grad * Z).sum(axis=axis, keepdims=True))
        return (Xgrad, )