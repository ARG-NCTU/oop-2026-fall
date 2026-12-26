import numpy as np

from abc import ABC, abstractmethod

from ..tensor import Tensor
from .module import Module

class Loss(Module, ABC):
    def __init__(self, reduction="mean"):
        super().__init__()
        if reduction not in ("mean", "sum", "none"):
            raise ValueError
        self.reduction = reduction

    @abstractmethod
    def forward(self, pred, target):
        pass

    def _reduce(self, loss):
        if self.reduction == "mean":
            return loss.mean()
        elif self.reduction == "sum":
            return loss.sum()
        return loss

class MSELoss(Loss):
    def forward(self, pred, target):
        if not isinstance(pred, Tensor):
             raise TypeError("pred must be a Tensor")
        if not isinstance(target, Tensor):
            target = Tensor(target, requires_grad=False)

        if not pred.data.shape == target.data.shape:
            raise ValueError("pred and target should have the same shape")
        
        loss = (pred - target) ** 2
        loss = self._reduce(loss)
        return loss

class CrossEntropyLoss(Loss):
    def forward(self, logits, target):
        if not isinstance(logits, Tensor):
            raise TypeError("logits must be a Tensor")
        if not isinstance(target, Tensor):
            target = Tensor(target, requires_grad=False)
        
        if target.data.ndim == 1:
            num_classes = logits.data.shape[1]
            target_onehot = np.eye(num_classes)[target.data.astype(int)]
            target_onehot = Tensor(target_onehot, requires_grad=False)
        elif target.data.ndim == 2:
            target_onehot = target
        else:
            raise ValueError
        
        m = np.max(logits.data, axis=-1, keepdims=True)
        m = Tensor(m, requires_grad=False)
        diff = logits - m
        exp_diff = diff.exp()
        sum_exp = exp_diff.sum(axis=-1, keepdims=True)
        log_sum_exp = sum_exp.log()
        log_softmax = diff - log_sum_exp

        loss = -(target_onehot * log_softmax).sum(axis=-1)
        loss = self._reduce(loss)
        return loss



        