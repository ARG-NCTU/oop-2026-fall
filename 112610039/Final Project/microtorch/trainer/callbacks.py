import numpy as np
import math


class Callback():
    def set_trainer(self, trainer):
        self.trainer = trainer

    def on_train_begin(self, logs=None):
        pass
    def on_train_end(self, logs=None):
        pass
    def on_epoch_begin(self, epoch, logs=None):
        pass
    def on_epoch_end(self, epoch, logs=None):
        pass
    def on_batch_begin(self, batch, logs=None):
        pass
    def on_batch_end(self, batch, logs=None):
        pass

class MetricLogger(Callback):
    def __init__(self, print_every=5):
        self.history = {
            "train_loss": [],
            "val_loss": [],
            "train_acc": [],
            "val_acc": []
        }

        if not isinstance(print_every, int):
            raise TypeError
        if print_every < 0:
            raise ValueError
        self.print_every = print_every
    
    def on_train_begin(self, logs=None):
        self.history["train_loss"] = []
        self.history["val_loss"] = []
        self.history["train_acc"] = []
        self.history["val_acc"] = []
        print(f"train begin")

    def on_train_end(self, logs=None):
        print(f"train end")


    def on_epoch_begin(self, epoch, logs=None):
        print(f"epoch No.{epoch} begin")

    def on_epoch_end(self, epoch, logs=None):
        if logs["train_loss"] is not None:
            self.history["train_loss"].append(logs["train_loss"])
        if logs["val_loss"] is not None:
            self.history["val_loss"].append(logs["val_loss"])
        if logs["train_acc"] is not None:
            self.history["train_acc"].append(logs["train_acc"])
        if logs["val_acc"] is not None:
            self.history["val_acc"].append(logs["val_acc"])

        if self.print_every == 0 or epoch % self.print_every == 0:
            if logs["train_loss"] is not None:
                print(f"train loss: {logs["train_loss"]}")
            if logs["val_loss"] is not None:
                print(f"val loss: {logs["val_loss"]}")
            if logs["train_acc"] is not None:
                print(f"train acc: {logs["train_acc"]}")
            if logs["val_acc"] is not None:
                print(f"val acc: {logs["val_acc"]}")

class EarlyStopping(Callback):
    def __init__(self, monitor="val_loss", patience=5, min_delta=0.0, mode="min"):
        if not isinstance(monitor, str):
            raise TypeError
        if monitor not in ("train_loss", "val_loss", "train_acc", "val_acc"):
            raise ValueError("monitor must be one of train_loss, val_loss, train_acc, val_acc")
        self.monitor = monitor

        if not isinstance(patience, int):
            raise TypeError
        if not patience >= 1:
            raise ValueError
        self.patience = patience

        if not isinstance(min_delta, (int, float)):
            raise TypeError
        if not min_delta >= 0:
            raise ValueError
        self.min_delta = min_delta

        if not isinstance(mode, str):
            raise TypeError
        if mode not in ("min", "max"):
            raise ValueError("mode should be either min or max")
        self.mode = mode

        if self.mode == "min":
            self.best_score = math.inf
        else:
            self.best_score = -math.inf
        self.wait = 0

    def on_epoch_end(self, epoch, logs):
        found_better = False
        if self.mode == "min":
            if logs[self.monitor] < self.best_score - self.min_delta:
                found_better = True
        else:
            if logs[self.monitor] > self.best_score + self.min_delta:
                found_better = True
        
        if found_better:
            self.best_score = logs[self.monitor]
            self.wait = 0
        else:
            self.wait += 1

        if self.wait >= self.patience:
            self.trainer.stop_training = True

class ModelCheckpoint(Callback):
    def __init__(self, filepath, monitor="val_loss", mode="min", save_best_only=True):
        if not isinstance(filepath, str):
            raise TypeError
        self.filepath = filepath

        if not isinstance(monitor, str):
            raise TypeError
        if monitor not in ("train_loss", "val_loss", "train_acc", "val_acc"):
            raise ValueError("monitor must be one of train_loss, val_loss, train_acc, val_acc")
        self.monitor = monitor

        if not isinstance(mode, str):
            raise TypeError
        if mode not in ("min", "max"):
            raise ValueError("mode should be either min or max")
        self.mode = mode

        if not isinstance(save_best_only, bool):
            raise TypeError
        self.save_best_only = save_best_only

        if self.mode == "min":
            self.best_score = math.inf
        else:
            self.best_score = -math.inf

    def on_epoch_end(self, epoch, logs=None):
        found_better = False
        if self.mode == "min":
            if logs[self.monitor] < self.best_score:
                found_better = True
        else:
            if logs[self.monitor] > self.best_score:
                found_better = True
        
        if found_better:
            self.best_score = logs[self.monitor]

        if found_better or not self.save_best_only:
            state = self.trainer.model.state_dict()
            np.savez(self.filepath, **state)

