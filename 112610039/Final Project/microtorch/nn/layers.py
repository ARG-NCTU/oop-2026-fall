import numpy as np

from ..tensor import Tensor
from .module import Parameter, Module
from ..autograd import ReLU, Sigmoid, Softmax

class Linear(Module):
    def __init__(self, in_features, out_features, bias=True, init="he"):
        super().__init__()

        self.in_features = in_features
        self.out_features = out_features

        if init == "xavier":
            sigma = (2 / (self.in_features + self.out_features)) ** 0.5
        elif init == "he":
            sigma = (2 / self.in_features) ** 0.5
        else:
            raise ValueError
        
        init_weight = np.random.normal(scale=sigma, size=(self.in_features, self.out_features))
        self.weight = Parameter(init_weight)

        self.bias = Parameter(np.zeros((self.out_features, ))) if bias else None

    def forward(self, x):
        out = x @ self.weight
        if self.bias is not None:
            out = out + self.bias

        return out

class ReLULayer(Module):
    def __init__(self):
        super().__init__()

    def forward(self, x):
        return ReLU.apply(x)

class SigmoidLayer(Module):
    def __init__(self):
        super().__init__()

    def forward(self, x):
        return Sigmoid.apply(x)

class SoftmaxLayer(Module):
    def __init__(self, axis=-1):
        super().__init__()
        self.axis = axis

    def forward(self, x):
        return Softmax.apply(x, self.axis)

class Dropout(Module):
    def __init__(self, p=0.5):
        super().__init__()

        if isinstance(p, (int, float)) and 0 <= p < 1:
            self.p = p
        else:
            raise ValueError

    def forward(self, x):
        if not self.training or self.p == 0:
            return x

        mask = (np.random.random(x.data.shape) >= self.p).astype(x.data.dtype)

        scale = 1.0 / (1.0 - self.p)

        mask_tensor = Tensor(mask * scale, requires_grad=False)

        output = x * mask_tensor

        return output
