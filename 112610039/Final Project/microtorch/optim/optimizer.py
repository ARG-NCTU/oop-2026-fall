from abc import ABC, abstractmethod
import numpy as np

from ..nn.module import Parameter

class Optimizer(ABC):
    def __init__(self, params, lr):
        self.params = list(params)
        for param in params:
            if not isinstance(param, Parameter):
                raise TypeError("all items in params should be Parameters")

        if not isinstance(lr, float):
            raise TypeError
        if lr < 0.0:
            raise ValueError
        self.lr = lr
        
        self.state = {}
    
    def zero_grad(self):
        for param in self.params:
            param.zero_grad()

    @abstractmethod
    def step(self):
        pass

class SGD(Optimizer):
    def __init__(self, params, lr=0.01, momentum=0.0, weight_decay=0.0):
        super().__init__(params, lr)
        if not isinstance(momentum, (int, float)) or not isinstance(weight_decay, (int, float)):
            raise TypeError
        if momentum < 0 or weight_decay < 0:
            raise ValueError
        self.momentum = momentum
        self.weight_decay = weight_decay

        if self.momentum > 0:
            for param in self.params:
                self.state[id(param)] = {"v": np.zeros_like(param.data)}

    def step(self):
        for param in self.params:
            if param.grad is None:
                continue

            if self.weight_decay > 0:
                new_grad = param.grad + self.weight_decay * param.data
            else: 
                new_grad = param.grad
            
            if self.momentum > 0:
                new_v = self.momentum * self.state[id(param)]["v"] + new_grad
                param.data -= self.lr * new_v
                self.state[id(param)]["v"] = new_v
            else:
                param.data -= self.lr * new_grad
            
class Adam(Optimizer):
    def __init__(self, params, lr=0.001, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.0):
        super().__init__(params, lr)

        if not isinstance(betas, tuple):
            raise TypeError
        if not len(betas) == 2:
            raise ValueError
        if not 0 <= betas[0] < 1 or not 0 <= betas[1] < 1:
            raise ValueError
        self.betas = betas

        if not isinstance(eps, (int, float)):
            raise TypeError
        if not eps > 0:
            raise ValueError
        self.eps = eps

        if not isinstance(weight_decay, (int, float)):
            raise TypeError
        if weight_decay < 0:
            raise ValueError
        self.weight_decay = weight_decay

        self.state = {}
        for param in self.params:
            self.state[id(param)] = {
                "step": 0,
                "exp_avg": np.zeros_like(param.data),
                "exp_avg_sq": np.zeros_like(param.data)
            }
        
    def step(self):
        for param in self.params:
            state = self.state[id(param)]
            state["step"] += 1

            grad = param.grad
            if self.weight_decay > 0:
                grad = param.grad + self.weight_decay * param.data

            state["exp_avg"] = self.betas[0] * state["exp_avg"] + (1 - self.betas[0]) * grad
            state["exp_avg_sq"] = self.betas[1] * state["exp_avg_sq"] + (1 - self.betas[1]) * (grad ** 2)

            mt = state["exp_avg"] / (1 - (self.betas[0] ** state["step"]))
            vt = state["exp_avg_sq"] / (1 - (self.betas[1] ** state["step"]))

            param.data -= self.lr * mt / ((vt ** 0.5) + self.eps)

