from abc import ABC, abstractmethod

from ..tensor import Tensor

class Parameter(Tensor):
    def __init__(self, data):
        super().__init__(data, requires_grad=True)


class Module(ABC):
    def __init__(self):
        super().__setattr__("_parameters", {})
        super().__setattr__("_modules", {})
        super().__setattr__("training", True)
    
    def __setattr__(self, name, value):
        self._parameters.pop(name, None)
        self._modules.pop(name, None)
        if isinstance(value, Parameter):
            self._parameters[name] = value
        elif isinstance(value, Module):
            self._modules[name] = value
        super().__setattr__(name, value)

    def named_parameters(self, prefix=""):
        memo = set()
        yield from self._named_parameters(prefix, memo)
    def _named_parameters(self, prefix, memo):
        for name, param in self._parameters.items():
            if id(param) not in memo:
                memo.add(id(param))
                full_name = f"{prefix}.{name}" if prefix else name
                yield full_name, param

        for name, submodule in self._modules.items():
            child_prefix = f"{prefix}.{name}" if prefix else name
            yield from submodule._named_parameters(child_prefix, memo)

    def parameters(self):
        for name, param in self.named_parameters():
            yield param

    def zero_grad(self):
        for param in self.parameters():
            param.zero_grad()

    def train(self, mode=True):
        self.training = mode
        for submodule in self._modules.values():
            submodule.train(mode)
        return self

    def eval(self):
        return self.train(False)

    @abstractmethod
    def forward(self, *args, **kwargs):
        raise NotImplementedError

    def __call__(self, *args, **kwargs):
        return self.forward(*args, **kwargs)

    def state_dict(self):
        return {
            name: param.data.copy()
            for name, param in self.named_parameters()
        }

class Sequential(Module):
    def __init__(self, *layers):
        super().__init__()
        for index, layer in enumerate(layers):
            self._modules[str(index)] = layer

    def forward(self, x):
        for layer in self._modules.values():
            x = layer(x)
        return x

    def __getitem__(self, index):
        return self._modules[str(index)]

    def __len__(self):
        return len(self._modules)

    def __iter__(self):
        return iter(self._modules.values())
