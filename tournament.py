from typing import List, Tuple

from ex3 import FlameFactory, TransformCreatureFactory
from ex3.factories import CreatureFactory
from ex3.creatures import Creature
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
    NormalStrategy,
)


Opponent = Tuple[CreatureFactory, BattleStrategy]


def battle(opponents: List[Opponent]) -> None:
    entities: List[Tuple[Creature, BattleStrategy]] = []
    for factory, strategy in opponents:
        entities.append((factory.create_base(), strategy))

    print("*** Tournament ***")
    print(f"{len(entities)} opponents involved")

    for first_index in range(len(entities)):
        for second_index in range(first_index + 1, len(entities)):
            first, first_strategy = entities[first_index]
            second, second_strategy = entities[second_index]
            print("\n* Battle *")
            print(first.describe())
            print("vs.")
            print(second.describe())
            print("now fight!")
            try:
                first_strategy.act(first)
                second_strategy.act(second)
            except InvalidStrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


def main() -> None:
    flame_factory: CreatureFactory = FlameFactory()
    transform_factory: CreatureFactory = TransformCreatureFactory()
    normal: BattleStrategy = NormalStrategy()
    aggressive: BattleStrategy = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print("  [(Flameling+Normal), (Shiftling+Aggressive)]")
    battle(
        [
            (flame_factory, normal),
            (transform_factory, aggressive),
        ]
    )

    print("\nTournament 1 (error)")
    print("  [(Shiftling+Aggressive), (Flameling+Aggressive)]")
    battle(
        [
            (transform_factory, aggressive),
            (flame_factory, aggressive),
        ]
    )


if __name__ == "__main__":
    main()
