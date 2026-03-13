def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    new_artifact = sorted(artifacts, key=lambda artifact:
                          artifact.get('power', 1), reverse=True)
    return (new_artifact)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    filtered_mages = list(filter(lambda power:
                                 power.get('power', 1) >= min_power, mages))
    return (filtered_mages)


def spell_transformer(spells: list[str]) -> list[str]:
    transformed_spells = list(map(lambda spell: "* " + spell + " *", spells))
    return (transformed_spells)


def mage_stats(mages: list[dict]) -> dict:
    try:
        max_power = max(mages, key=lambda x: x['power'])
        min_power = min(mages, key=lambda x: x['power'])
        total_power = sum(map(lambda x: x['power'], mages))
        avg_power = total_power / len(mages)
        return {"max_power": max_power["power"],
                "min_power": min_power["power"],
                "avg_power": round(avg_power, 2)}
    except Exception:
        return {"max_power": 0, "min_power": 0, "avg_power": 0}


def main() -> None:
    artifacts = [{'name': 'Fire Staff', 'power': 92, 'type': 'weapon'},
                 {'name': 'Crystal Orb', 'power': 85, 'type': 'relic'},
                 {'name': 'Light Prism', 'power': 72, 'type': 'focus'},
                 {'name': 'Water Chalice', 'power': 81, 'type': 'armor'}]
    spells = ['fireball', 'heal', 'shield']
    print("\nTesting artifact sorter...")
    sorter = artifact_sorter(artifacts)
    if sorter:
        try:
            print(f"{sorter[0]['name']} ({sorter[0]['power']} power) "
                  f"comes before {sorter[1]['name']} ({sorter[1]['power']} "
                  "power)")
        except Exception:
            print("Can't find [power] key please provide a valid mage list!!")
    print("\nTesting spell transformer...")
    spell_list = spell_transformer(spells)
    for spell in spell_list:
        print(spell, end=" ")
    print()


main()
