import numpy as np

from .callbacks import Callback, MetricLogger, EarlyStopping, ModelCheckpoint
from ..nn.module import Module
from ..nn.loss import Loss
from ..optim.optimizer import Optimizer
from ..data.dataset import DataLoader


class Trainer():
    def __init__(self, model, optimizer, criterion, callbacks=None, metric_fn=None):
        if not isinstance(model, Module):
            raise TypeError("model must be an instance of Module")
        self.model = model

        if not isinstance(optimizer, Optimizer):
            raise TypeError("optimizer must be an instance of Optimizer")
        self.optimizer = optimizer

        if not isinstance(criterion, Loss):
            raise TypeError("criterion must be an instance of Loss")
        self.criterion = criterion

        self.callbacks = []
        if callbacks is not None:
            if isinstance(callbacks, Callback):
                self.callbacks.append(callbacks)
                callbacks.set_trainer(self)
            elif isinstance(callbacks, (tuple, list)):
                for callback in callbacks:
                    if not isinstance(callback, Callback):
                        raise TypeError("All callbacks should be instances of Callback")
                    self.callbacks.append(callback)
                    callback.set_trainer(self)
            else:
                raise TypeError("callbacks should be either a Callback or a tuple of Callbacks")

        self.metric_fn = metric_fn

        self.stop_training = False

    def fit(self, train_loader, epochs, val_loader=None):
        if not isinstance(train_loader, DataLoader):
            raise TypeError("train_loader should be an instance of DataLoader")
        if not isinstance(epochs, int):
            raise TypeError
        if not epochs >= 1:
            raise ValueError
        if val_loader is not None and not isinstance(val_loader, DataLoader):
            raise TypeError("val_loader should be and instance of DataLoader")

        for callback in self.callbacks:
            callback.on_train_begin()

        history = {
            "train_loss": [],
            "val_loss": [],
            "train_acc": [],
            "val_acc": []
        }
        
        for epoch_index in range(epochs):
            for callback in self.callbacks:
                callback.on_epoch_begin(epoch_index)

            epoch_logs = {
                "train_loss": None,
                "val_loss": None,
                "train_acc": None,
                "val_acc": None
            }
                
            self.model.train()

            total_data = 0
            sum_of_loss = 0.0
            sum_of_acc = 0.0
            
            for batch_index, batch in enumerate(train_loader):
                for callback in self.callbacks:
                    callback.on_batch_begin(batch_index)
             
                self.optimizer.zero_grad()
                
                batch_x, batch_y = batch[:-1], batch[-1]

                pred = self.model(*batch_x)

                loss = self.criterion(pred, batch_y)

                loss.backward()

                self.optimizer.step()

                num_data = batch_y.data.shape[0]
                total_data += num_data

                if self.criterion.reduction == "mean":
                    sum_of_loss += num_data * float(loss.data)
                elif self.criterion.reduction == "sum":
                    sum_of_loss += float(loss.data)
                else:
                    raise ValueError("criterion.reduction must be either mean or sum to evaluate")

                if self.metric_fn is not None:
                    sum_of_acc += num_data * float(self.metric_fn(pred, batch_y))

                batch_logs = {"batch_loss": float(loss.data)}

                for callback in self.callbacks:
                    callback.on_batch_end(batch_index, batch_logs)

            epoch_logs["train_loss"] = sum_of_loss / total_data
            if self.metric_fn is not None:
                epoch_logs["train_acc"] = sum_of_acc / total_data
            
            self.model.eval()

            if val_loader is not None:
                val_results = self.evaluate(val_loader)
                epoch_logs["val_loss"] = val_results["val_loss"]
                epoch_logs["val_acc"] = val_results.get("val_acc")

            for key, value in epoch_logs.items():
                if value is not None:
                    history[key].append(value)
            
            for callback in self.callbacks:
                callback.on_epoch_end(epoch_index, logs=epoch_logs)

            if self.stop_training == True:
                break

        for callback in self.callbacks:
            callback.on_train_end()

        return history

    def evaluate(self, val_loader):
        total_data = 0
        sum_of_loss = 0.0
        sum_of_acc = 0.0
        
        for batch in val_loader:

            val_x, val_y = batch[:-1], batch[-1]

            pred = self.model(*val_x)

            loss = self.criterion(pred, val_y)

            num_data = val_y.data.shape[0]
            total_data += num_data

            if self.criterion.reduction == "mean":
                sum_of_loss += num_data * float(loss.data)
            elif self.criterion.reduction == "sum":
                sum_of_loss += float(loss.data)
            else:
                raise ValueError("criterion.reduction must be either mean or sum to evaluate")

            if self.metric_fn is not None:
                sum_of_acc += num_data * float(self.metric_fn(pred, val_y))

        final_loss = sum_of_loss / total_data
        final_acc = sum_of_acc / total_data

        result = {"val_loss": final_loss}
        if self.metric_fn is not None:
            result["val_acc"] = final_acc
        return result
