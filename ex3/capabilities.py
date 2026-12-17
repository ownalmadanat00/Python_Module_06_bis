from abc import ABC, abstractmethod


class TransformCapability(ABC):
    """An optional ability, separate from the Creature family."""

    def __init__(self) -> None:
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def revert(self) -> str:
        raise NotImplementedError
