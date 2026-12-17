from typing import List, Tuple

from ex3 import FlameFactory, TransformCreatureFactory
from ex3.factories import CreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(
    first_factory: CreatureFactory,
    second_factory: CreatureFactory,
) -> None:
    first = first_factory.create_base()
    second = second_factory.create_base()
    print(first.describe())
    print("vs.")
    print(second.describe())
    print("fight!")
    print(first.attack())
    print(second.attack())


def main() -> None:
    factories: List[CreatureFactory] = [
        FlameFactory(),
        TransformCreatureFactory(),
    ]
    print("Testing factory")
    test_factory(factories[0])
    print("\nTesting factory")
    test_factory(factories[1])
    print("\nTesting battle")
    pair: Tuple[CreatureFactory, CreatureFactory] = (
        factories[0],
        factories[1],
    )
    test_battle(pair[0], pair[1])


if __name__ == "__main__":
    main()
