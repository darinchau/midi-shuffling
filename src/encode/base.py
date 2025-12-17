from abc import ABC, abstractmethod
from typing import Any, TypeVar, Generic
import io

T = TypeVar('T')


class MidiEncoder(ABC, Generic[T]):
    @abstractmethod
    def encode(self, midi_data: bytes) -> T:
        pass

    @abstractmethod
    def decode(self, encoded_data: T) -> bytes:
        pass

    def __call__(self, data: dict[str, Any]) -> Any:
        data['file'] = self.encode(data['file'])
        return data
