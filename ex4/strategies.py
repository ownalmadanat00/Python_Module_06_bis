from abc import ABC, abstractmethod

from ex3.capabilities import TransformCapability
from ex3.creatures import Creature


class InvalidStrategyError(Exception):
    """Raised when a strategy cannot act on a creature."""


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, entity: Creature) -> bool:
        raise NotImplementedError

    @abstractmethod
    def act(self, entity: Creature) -> None:
        raise NotImplementedError


class NormalStrategy(BattleStrategy):
    def is_valid(self, entity: Creature) -> bool:
        return True

    def act(self, entity: Creature) -> None:
        if not self.is_valid(entity):
            raise InvalidStrategyError(
                f"Invalid Creature '{entity.name}' for normal strategy"
            )
        print(entity.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, entity: Creature) -> bool:
        return isinstance(entity, TransformCapability)

    def act(self, entity: Creature) -> None:
        if not isinstance(entity, TransformCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{entity.name}' for this "
                "aggressive strategy"
            )
        print(entity.transform())
        print(entity.attack())
        print(entity.revert())
