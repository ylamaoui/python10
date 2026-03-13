import time
from functools import wraps
from typing import Any


def spell_timer(func: callable) -> callable:
    @wraps(func)
    def fireball(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"Casting {result['name']}...")
        end = time.perf_counter()
        value = float(end - start)
        print(f"Spell completed in {value:.2f} seconds")
        print(f"Result: {result['name'].capitalize()} cast!")
        return (result)
    return (fireball)


def power_validator(min_power: int) -> callable:
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            else:
                power = args[-1]
            if power >= min_power:
                return (func(*args, **kwargs))
            return ("Insufficient power for this spell")
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    attempt = max_attempts

    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper() -> Any:
            nonlocal attempt
            while attempt > 0:
                try:
                    return (func())
                except Exception:
                    print("Spell failed, retrying...")
                attempt -= 1
            return ("Spell casting failed after max_attempts attempts")
        return (wrapper)
    return (decorator)


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return (False)
        i = 0
        while i < len(name):
            if name[i].isalpha() or name[i] == " ":
                i += 1
            else:
                return (False)
        return (True)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return (f"Successfully cast {spell_name} with {power} power")


def main() -> None:
    print("\nTesting spell timer...")

    @spell_timer
    def timer_func(spell: str) -> str:
        return {"name": spell}

    timer_func("fireball")
    print("\nTesting MageGuild...")
    mage = MageGuild()
    print(mage.validate_mage_name("Dumbeldor"))
    print(mage.validate_mage_name("Vl"))
    print(mage.cast_spell("Lightning", 15))
    print(mage.cast_spell("fire", 4))


main()
