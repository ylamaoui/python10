from functools import reduce, partial, lru_cache, singledispatch
import operator
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    result = 0
    if len(spells) > 0:
        if operation == "add":
            result = reduce(operator.add, spells, 0)
        elif operation == "multiply":
            result = reduce(operator.mul, spells, 1)
        elif operation == "max":
            result = max(spells)
        elif operation == "min":
            result = min(spells)
        else:
            result = 0
    else:
        result = 0
    return result


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    if callable(base_enchantment):
        fire_enchant = partial(base_enchantment, 50, "fire")
        ice_enchant = partial(base_enchantment, 50, "ice")
        lightning_enchant = partial(base_enchantment, 50, "lightning")
        return {"fire_enchant": fire_enchant, "ice_enchant": ice_enchant,
                "lightning_enchant": lightning_enchant}
    return {"fire_enchant": lambda: "Enchantment Failed: Base not callable",
            "ice_enchant": lambda: "Enchantment Failed: Base not callable",
            "lightning_enchant": lambda: "Enchantment Failed"}


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return (memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2))


def spell_dispatcher() -> callable:
    @singledispatch
    def the_dispatcher(arg: Any) -> str:
        return (f"Default spell: type ({arg}) is not specified...")

    @the_dispatcher.register
    def _(arg: int) -> str:
        return (f"Numerical Spell: Amplifying power to {arg}!")

    @the_dispatcher.register
    def _(arg: str) -> str:
        return (f"Incantation Spell: Chanting '{arg.upper()}'!")

    @the_dispatcher.register
    def _(arg: list) -> str:
        return (f"Combo Spell: Executing {len(arg)} steps!")
    return the_dispatcher


def main() -> None:
    print("\nTesting spell reducer...")
    print("Sum:", spell_reducer([25, 25, 50], "add"))
    print("Product:", spell_reducer([24, 10000], "multiply"))
    print("Max:", spell_reducer([10, 25, 18, 40], "max"))
    print("\nTesting memoized fibonacci...")
    print("Fib(10):", memoized_fibonacci(10))
    print("Fib(15):", memoized_fibonacci(15))


main()
