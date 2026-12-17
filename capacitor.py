from typing import Protocol

from ex3 import TransformCreatureFactory


class TransformableCreature(Protocol):
    def describe(self) -> str:
        ...

    def attack(self) -> str:
        ...

    def transform(self) -> str:
        ...

    def revert(self) -> str:
        ...


def demonstrate_transformation(
    label: str,
    creature: TransformableCreature,
) -> None:
    print(f"  {label}:")
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


def main() -> None:
    factory: TransformCreatureFactory = TransformCreatureFactory()
    base = factory.create_base()
    evolved = factory.create_evolved()
    print("Testing Creature with transform capability")
    demonstrate_transformation("base", base)
    demonstrate_transformation("evolved", evolved)


if __name__ == "__main__":
    main()
