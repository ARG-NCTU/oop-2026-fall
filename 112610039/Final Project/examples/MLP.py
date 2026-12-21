import numpy as np
import matplotlib.pyplot as plt
import os

from microtorch.tensor import Tensor
from microtorch.nn.layers import Linear, ReLULayer, Dropout
from microtorch.nn.module import Sequential
from microtorch.data.dataset import TensorDataset, DataLoader
from microtorch.nn.loss import CrossEntropyLoss
from microtorch.trainer.trainer import Trainer
from microtorch.trainer.callbacks import MetricLogger, EarlyStopping, ModelCheckpoint
from microtorch.optim.optimizer import Adam

# 0. hyperparameters

seed = 42
num_per_class = 500
num_classes = 3
noise = 0.05
spiral_curl = 2

train_proportion = 0.7
val_proportion = 0.15
test_proportion = 1 - train_proportion - val_proportion

batch_size = 32
shuffle = True
drop_last = False

learning_rate = 1.5e-3
num_epochs = 200

# 1. generate spiral dataset

def generate_spiral_data(num_per_class=200, num_classes=3, spiral_curl=2, seed=seed, noise=0.04, shuffle=True):
    rng = np.random.default_rng(seed)

    total_samples = num_per_class * num_classes

    X = np.zeros((total_samples, 2), dtype=np.float64)
    y = np.zeros(total_samples, dtype=np.float64)

    for k in range(num_classes):

        start_index = k * num_per_class
        end_index = (k + 1) * num_per_class

        r = np.linspace(0.05, 1.0, num_per_class)

        theta = spiral_curl * np.pi * r + 2 * np.pi * k / num_classes

        x_coordinate = r * np.cos(theta)
        y_coordinate = r * np.sin(theta)

        points = np.column_stack((x_coordinate, y_coordinate))

        points += rng.normal(loc=0.0, scale=noise, size=(num_per_class, 2))

        X[start_index:end_index] = points
        y[start_index:end_index] = k

    if not shuffle:
        return X, y

    random_indices = np.random.permutation(range(total_samples))
    X_shuffled = X[random_indices]
    y_shuffled = y[random_indices]
    return X_shuffled, y_shuffled

X, y = generate_spiral_data(num_per_class=num_per_class, num_classes=num_classes, spiral_curl=spiral_curl, noise=noise)

# 2. split data into training / validataion / testing

total_samples = num_per_class * num_classes
train_end = int(total_samples * train_proportion)
val_end = int(total_samples * (train_proportion + val_proportion))

train_X = X[:train_end]
train_y = y[:train_end]
val_X = X[train_end:val_end]
val_y = y[train_end:val_end]
test_X = X[val_end:]
test_y = y[val_end:]

train_dataset = TensorDataset(train_X, train_y)
val_dataset = TensorDataset(val_X, val_y)
test_dataset = TensorDataset(test_X, test_y)

train_loader = DataLoader(dataset=train_dataset, batch_size=batch_size, shuffle=shuffle, drop_last=drop_last)
val_loader = DataLoader(dataset=val_dataset, batch_size=batch_size, shuffle=shuffle, drop_last=drop_last)
test_loader = DataLoader(dataset=test_dataset, batch_size=batch_size, shuffle=shuffle, drop_last=drop_last)

# 3. define network structure

MLP = Sequential(
    Linear(2, 128),
    ReLULayer(),
    Dropout(0.1),
    Linear(128, 128),
    ReLULayer(),
    Dropout(0.1),
    Linear(128, num_classes)
)

# 4. accuracy function

def accuracy(pred, target):
    if pred.data.ndim != 2:
        raise ValueError("pred should have shape (N, C)")

    pred_labels = np.argmax(pred.data, axis=1)

    if target.data.ndim == 1:
        target_labels = target.data.astype(np.int64)
    elif target.data.ndim == 2:
        if target.data.shape != pred.data.shape:
            raise ValueError("One-hot target shape should match pred shape")
        target_labels = np.argmax(target.data, axis=1)
    else:
        raise ValueError("target should have shape (N, ) or (N, C)")

    accuracy = float(np.mean(pred_labels == target_labels))
    return accuracy
    
# 5. training pipeline

optimizer = Adam(MLP.parameters(), lr=learning_rate)

criterion = CrossEntropyLoss()

metric_logger = MetricLogger(print_every=0)

early_stopping = EarlyStopping(monitor="val_loss", patience=6, mode="min")

model_checkpoint = ModelCheckpoint(filepath="examples/outputs/checkpoint", monitor="val_loss", mode="min")

trainer = Trainer(model=MLP, optimizer=optimizer, criterion=criterion, callbacks=[metric_logger, early_stopping, model_checkpoint], metric_fn = accuracy)

train_history = trainer.fit(train_loader=train_loader, epochs=num_epochs, val_loader=val_loader)

test_result = trainer.evaluate(test_loader)

print(f"test_loss: {test_result["val_loss"]}")
if test_result["val_acc"] is not None:
    print(f"test_acc: {test_result["val_acc"]}")

# 6. plot graphs

def plot_spiral_data(X, y, save_path):
    plt.figure(figsize=(7, 7))

    scatter = plt.scatter(
        X[:, 0],
        X[:, 1],
        c=y,
        cmap="viridis",
        s=25,
        alpha=0.8,
        edgecolors="none"
    )

    plt.title("Spiral Dataset Distribution")
    plt.xlabel("X1")
    plt.ylabel("X2")

    plt.legend(
        *scatter.legend_elements(),
        title="Classes"
    )

    plt.axis("equal")
    plt.grid(alpha=0.2)

    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()

def _has_data(seq):
    return seq is not None and len(seq) > 0
def plot_training_curves(history, save_path):
    train_loss = history.get("train_loss")
    val_loss = history.get("val_loss")
    train_acc = history.get("train_acc")
    val_acc = history.get("val_acc")

    has_train_loss = _has_data(train_loss)
    has_val_loss = _has_data(val_loss)
    has_train_acc = _has_data(train_acc)
    has_val_acc = _has_data(val_acc)

    if not has_train_loss and not has_val_loss:
        raise ValueError("there is no availalbe loss to be plotted in history")

    has_acc_plot = has_train_acc or has_val_acc
    num_epochs = len(train_loss) if has_train_loss else len(val_loss)
    epochs = np.arange(1, num_epochs + 1)

    if has_val_loss:
        best_epoch = int(np.argmin(val_loss)) + 1
    else:
        best_epoch = int(np.argmin(train_loss)) + 1

    if has_acc_plot:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        ax_loss, ax_acc = axes[0], axes[1]
    else:
        fig, ax_loss = plt.subplots(1, 1, figsize=(7, 5))
        ax_acc = None

    if has_train_loss:
        ax_loss.plot(epochs, train_loss, label="Train Loss")
    if has_val_loss:
        ax_loss.plot(epochs, val_loss, label="Validation Loss")
        ax_loss.scatter(best_epoch, val_loss[best_epoch - 1], marker="*", s=150, zorder=5)
    elif has_train_loss:
        ax_loss.scatter(best_epoch, train_loss[best_epoch - 1], marker="*", s=150, zorder=5)

    ax_loss.axvline(best_epoch, linestyle="--", label=f"Best Epoch: {best_epoch}")
    ax_loss.set_title("Training and Validation Loss" if has_val_loss else "Training Loss")
    ax_loss.set_xlabel("Epoch")
    ax_loss.set_ylabel("Loss")
    ax_loss.legend()
    ax_loss.grid(alpha=0.3)

    if ax_acc is not None:
        if has_train_acc:
            ax_acc.plot(epochs, train_acc, label="Train Accuracy")
        if has_val_acc:
            ax_acc.plot(epochs, val_acc, label="Validation Accuracy")
            ax_acc.scatter(best_epoch, val_acc[best_epoch - 1], marker="*", s=150, zorder=5)
        elif has_train_acc:
            ax_acc.scatter(best_epoch, train_acc[best_epoch - 1], marker="*", s=150, zorder=5)

        ax_acc.axvline(best_epoch, linestyle="--", label=f"Best Epoch: {best_epoch}")
        ax_acc.set_title("Training and Validation Accuracy" if has_val_acc else "Training Accuracy")
        ax_acc.set_xlabel("Epoch")
        ax_acc.set_ylabel("Accuracy")
        ax_acc.legend()
        ax_acc.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()

def plot_decision_boundary(model, X_test, y_test, save_path):

    model.eval()

    x_min, x_max = X_test[:, 0].min() - 0.2, X_test[:, 0].max() + 0.2
    y_min, y_max = X_test[:, 1].min() - 0.2, X_test[:, 1].max() + 0.2

    xx, yy = np.meshgrid(np.linspace(x_min, x_max, 300), np.linspace(y_min, y_max, 300))

    grid_points = np.column_stack((xx.ravel(), yy.ravel()))

    logits = model(Tensor(grid_points))

    predictions = np.argmax(logits.data, axis=1)

    Z = predictions.reshape(xx.shape)

    plt.figure(figsize=(8, 7))

    plt.contourf(
        xx,
        yy,
        Z,
        alpha=0.3,
        cmap="viridis"
    )

    plt.scatter(
        X_test[:, 0],
        X_test[:, 1],
        c=y_test,
        cmap="viridis",
        edgecolors="black",
        s=35
    )

    plt.title("MLP Decision Boundary")
    plt.xlabel("X1")
    plt.ylabel("X2")
    plt.axis("equal")
    plt.grid(alpha=0.2)

    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()

os.makedirs("examples/outputs", exist_ok=True)

plot_spiral_data(X, y, "examples/outputs/spiral_dataset.png")

plot_training_curves(train_history, "examples/outputs/training_curves.png")

plot_decision_boundary(MLP, test_X, test_y, "examples/outputs/decision_boundary.png")
