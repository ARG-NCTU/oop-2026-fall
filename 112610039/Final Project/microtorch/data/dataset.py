from abc import ABC, abstractmethod
import math
import numpy as np

from ..tensor import Tensor

class Dataset(ABC):
    @abstractmethod
    def __len__(self):
        pass

    @abstractmethod
    def __getitem__(self, index):
        pass

class TensorDataset(Dataset):
    def __init__(self, *tensors):
        if not len(tensors) >= 1:
            raise ValueError("at least one tensor is required")
        
        processed_tensors = []
        for tensor in tensors:
            if not isinstance(tensor, (Tensor, np.ndarray)):
                raise TypeError("tensors must be Tensor or np.ndarray")
            
            if isinstance(tensor, Tensor):
                tensor = tensor.data
            if tensor.ndim == 0:
                raise ValueError("tensor must have at least one dimension")
            processed_tensors.append(tensor)
        
        num_samples = processed_tensors[0].shape[0]
        for tensor in processed_tensors[1:]:
            if tensor.shape[0] != num_samples:
                raise ValueError("all .shape[0] should be the same")

        self.tensors = tuple(processed_tensors)

    def __len__(self):
        return self.tensors[0].shape[0]

    def __getitem__(self, index):
        if not isinstance(index, (int, np.integer)):
            raise TypeError
        if not 0 <= index < len(self):
            raise IndexError("index out of range")
        return tuple(t[index] for t in self.tensors)


class DataLoader():
    def __init__(self, dataset, batch_size=32, shuffle=False, drop_last=False):
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be an instance of Dataset")
        self.dataset = dataset

        if not isinstance(batch_size, int):
            raise TypeError
        if not batch_size > 0:
            raise ValueError
        self.batch_size = batch_size

        if not isinstance(shuffle, bool):
            raise TypeError
        self.shuffle = shuffle

        if not isinstance(drop_last, bool):
            raise TypeError
        self.drop_last = drop_last

    def __len__(self):
        if self.drop_last:
            return len(self.dataset) // self.batch_size
        else:
            return math.ceil(len(self.dataset) / self.batch_size)

    def __iter__(self):
        indices = list(range(len(self.dataset)))
        if self.shuffle:
            indices = np.random.permutation(indices)

        for start in range(0, len(self.dataset), self.batch_size):
            
            end = min(start + self.batch_size, len(self.dataset))
            if self.drop_last and end - start < self.batch_size:
                continue

            batch_idx = indices[start:end]

            samples = [self.dataset[i] for i in batch_idx]

            num_tensors = len(samples[0])

            batch_array = []
            for k in range(num_tensors):
                batch_elements = [sample[k] for sample in samples]
                batchk = np.stack(batch_elements, axis=0)
                batchk = Tensor(batchk, requires_grad=False)
                batch_array.append(batchk)

            batch = tuple(batch_array)
            yield batch
