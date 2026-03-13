from typing import Any


def mage_counter() -> callable:
    count = 0

    def the_counter() -> int:
        nonlocal count
        count += 1
        return count
    return (the_counter)


def spell_accumulator(initial_power: int) -> callable:
    total_power = initial_power

    def the_accumulator(power: int) -> int:
        nonlocal total_power
        total_power += power
        return (total_power)
    return (the_accumulator)


def enchantment_factory(enchantment_type: str) -> callable:

    def the_factory(item_name: str) -> str:
        return (f"{enchantment_type} {item_name}")
    return (the_factory)


def memory_vault() -> dict[str, callable]:
    _vault = {}

    def store(key: str, value: Any) -> None:
        _vault[key] = value

    def recall(key: str) -> Any:
        if key in _vault:
            return (_vault[key])
        else:
            return ("Memory not found")
    return {"store": store, "recall": recall}


def main() -> None:
    print("\nTesting mage counter...")
    i = 1
    counter = mage_counter()
    while i <= 3:
        print(f"Call {i}: {counter()}")
        i += 1
    print("\nTesting enchantment factory...")
    flaming_factory = enchantment_factory("Flaming")
    frozen_factory = enchantment_factory("Frozen")
    print(flaming_factory("Sword"))
    print(frozen_factory("Shield"))


main()
