def spell_combiner(spell1: callable, spell2: callable) -> callable:
    if callable(spell1) and callable(spell2):
        return lambda x: (spell1(x), spell2(x))
    return lambda: ("Object not callable. Please provide a valid parametre")


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    if callable(base_spell):
        try:
            multiplier + 0
            return lambda x: (base_spell(x) * multiplier)
        except Exception:
            return lambda: ("Invalid type for the parametre."
                            "Please provide a valid one!")
    return lambda: ("Invalid type for the parametre."
                    "Please provide a valid one!")


def conditional_caster(condition: callable, spell: callable) -> callable:
    if callable(condition) and callable(spell):
        return lambda x: (spell(x) if condition(x) else "Spell fizzled")
    else:
        return lambda: ("Object not callable. "
                        "Please provide a valid parametre")


def spell_sequence(spells: list[callable]) -> callable:
    try:
        return lambda x: [s(x) for s in spells]
    except Exception:
        return lambda: ("Invalid type for the parametre."
                        " Please provide a valid one!")


def main() -> None:
    def fireball(target: str) -> str:
        return (f"Fireball hits {target}")

    def heal(target: str) -> str:
        return (f"Heals {target}")

    def base_spell(num: int) -> int:
        return (num)

    print("\nTesting spell combiner...")
    try:
        combined = spell_combiner(fireball, heal)
        target_spell, heal_spell = combined("Dragon")
        print(f"Combined spell result: {target_spell}, {heal_spell}")
    except Exception:
        print(combined())
    print("\nTesting power amplifier...")
    original = base_spell
    try:
        amplifier = power_amplifier(original, 3)
        print(f"Original: {original(10)}, Amplified: {amplifier(10)}")
    except Exception:
        print(amplifier())


main()
