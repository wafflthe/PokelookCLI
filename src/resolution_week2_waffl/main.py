import argparse
import requests
import sys


def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    compare_parser = subparsers.add_parser("compare", help="Compare two pokemon")
    compare_parser.add_argument("Pkmn1", type=str, help="Name of first pokemon to compare")
    compare_parser.add_argument("Pkmn2", type=str, help="Name of second pokemon to compare")

    moves_parser = subparsers.add_parser("moves", help="Lookup moves of a pkmn")
    moves_parser.add_argument("Pkmn", type=str, help="Pokemon to lookup moves of")

    group = moves_parser.add_mutually_exclusive_group()
    group.add_argument("-p", "--physical", action="store_true", help="Print physical moves only")
    group.add_argument("-s", "--special", action="store_true", help="Print special moves only")

    info_parser = subparsers.add_parser("info", help="General info of a pokemon")
    info_parser.add_argument("Pkmn", type=str, help="Name of pokemon to lookup info on")

    args = parser.parse_args()

    if args.command == "compare":
        Pkmn1 = args.Pkmn1.lower()
        req = requests.get(f"https://pokeapi.co/api/v2/pokemon/{Pkmn1}")
        if req.status_code != 200:
            print("API returned with error")
            sys.exit(1)
        data = req.json()

        types = [t["type"]["name"].capitalize() for t in data["types"]]
        types_str = "/".join(types)

        h = data["height"]
        height = h/10
        w = data["weight"]
        weight = w/10

        stats = {}
        for s in data["stats"]:
            stat_name = s["stat"]["name"]
            stat_value = s["base_stat"]
            stats[stat_name] = stat_value

        name1 = args.Pkmn1.capitalize()
        
        Pkmn2 = args.Pkmn2.lower()
        req = requests.get(f"https://pokeapi.co/api/v2/pokemon/{Pkmn2}")
        if req.status_code != 200:
            print("API returned with error")
            sys.exit(1)
        data = req.json()

        types2 = [t["type"]["name"].capitalize() for t in data["types"]]
        types_str2 = "/".join(types2)

        h2 = data["height"]
        height2 = h2/10
        w2 = data["weight"]
        weight2 = w2/10

        stats2 = {}
        for s in data["stats"]:
            stat_name = s["stat"]["name"]
            stat_value = s["base_stat"]
            stats2[stat_name] = stat_value
        
        name2 = args.Pkmn2.capitalize()
        
        print(f"\n=== Comparing {name1} vs {name2} ===\n")

        print(f"{'Attribute':15} {name1:>12}   {name2:>12}")
        print("-" * 45)
        print(f"{'Types':15} {types_str:>12}   {types_str2:>12}")
        print(f"{'Height (m)':15} {height:>12}   {height2:>12}")
        print(f"{'Weight (kg)':15} {weight:>12}   {weight2:>12}")
        print("\nBase Stats")
        print("-" * 45)
        print(f"{'HP':15} {stats['hp']:>12}   {stats2['hp']:>12}")
        print(f"{'Attack':15} {stats['attack']:>12}   {stats2['attack']:>12}")
        print(f"{'Defense':15} {stats['defense']:>12}   {stats2['defense']:>12}")
        print(f"{'Sp. Attack':15} {stats['special-attack']:>12}   {stats2['special-attack']:>12}")
        print(f"{'Sp. Defense':15} {stats['special-defense']:>12}   {stats2['special-defense']:>12}")
        print(f"{'Speed':15} {stats['speed']:>12}   {stats2['speed']:>12}")




    if args.command == "moves":
        if args.command == "moves":
            name = args.Pkmn.lower()
        req = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")
        if req.status_code != 200:
            print("Pokemon not found.")
            sys.exit(1)

        data = req.json()
        moves = data["moves"]

        print(f"\nMoves for {args.Pkmn.capitalize()}:\n")

        for m in moves:
            move_name = m["move"]["name"]
            move_url = m["move"]["url"]

            # Fetch move details
            r = requests.get(move_url)
            if r.status_code != 200:
                continue
            move_data = r.json()

            dmg_class = move_data["damage_class"]["name"]
            dmg_power = move_data

            # Filtering logic
            if args.physical and dmg_class != "physical":
                continue
            if args.special and dmg_class != "special":
                continue

            print(f"{move_name.replace('-', ' ').capitalize()}  ({dmg_class})")



    if args.command == "info":
        Pkmn = args.Pkmn.lower()
        req = requests.get(f"https://pokeapi.co/api/v2/pokemon/{Pkmn}")
        if req.status_code != 200:
            print("API returned with error")
            sys.exit(1)
        data = req.json()

        types = [t["type"]["name"].capitalize() for t in data["types"]]
        types_str = "/".join(types)

        h = data["height"]
        height = h/10
        w = data["weight"]
        weight = w/10

        stats = {}
        for s in data["stats"]:
            stat_name = s["stat"]["name"]
            stat_value = s["base_stat"]
            stats[stat_name] = stat_value

        name = args.Pkmn.capitalize()

        print(f"\nInfo for: {name}\n")
        print(f"Type(s): {types_str}")
        print(f"Height: {height} meters")
        print(f"Weight: {weight} kilos")
        print("-" * 20)
        print("Base stats:")
        print(f"HP: {stats['hp']}")
        print(f"Attack: {stats['attack']}")
        print(f"Defense: {stats['defense']}")
        print(f"Sp. Attack: {stats['special-attack']}")
        print(f"Sp. Defense: {stats['special-defense']}")
        print(f"Speed: {stats['speed']}")

if __name__ == "__main__":
    main()