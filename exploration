import random

player = {
    "gold": 50,
    "health potions": 0,
    "greater health potions": 0,
    "mana potions": 0,
    "hp": 100
}

location_events = {
    "Village": [
        "villager",
        "gold_1",
        "wandering merchant",
        "nothing"
    ],
    "Dark Forest": [
        "goblin",
        "gold_2",
        "wolf",
        "elf",
        "rare_herb"
    ],
    "Dungeon": [
        "skeleton",
        "gold_3",
        "dark_knight",
        "ancient_ruin",
        "treasure"
    ]
}

def random_event(location):
    event = random.choice(location_events[location])

    if event == "villager":
        player["health potions"] += 1
        print("You meet a friendly villager and receive a health potion!")

    elif event == "gold_1":
        player["gold"] += 10
        print("Nice! Found 10 gold!")

    elif event == "gold_2":
        player["gold"] += 25
        print("Yay! Found 25 gold!")

    elif event == "gold_3":
        player["gold"] += 50
        print("Yahoooo! Found 50 gold!")

    elif event == "wandering merchant":
        print("You meet a wandering merchant!")

    elif event == "wolf":
        print("You encounter a wild wolf! Fight or flee?")

    elif event == "goblin":
        print("A Goblin appeared! Beat it!")

    elif event == "elf":
        print("You meet a mysterious Elf in the woods!")

    elif event == "skeleton":
        print("A Skeleton appeared!")

    elif event == "dark_knight":
        print("You encounter a Dark Knight! Prepare for battle!")

    elif event == "rare_herb":
        player["health potions"] += 2
        print("You found a Rare Herb! (+2 Health Potions)")

    elif event == "ancient_ruin":
        player["gold"] += 30
        player["mana potions"] += 1
        print("You discovered an Ancient Ruin!")
        print("You received 30 Gold and 1 Mana Potion!")

    elif event == "treasure":
        player["gold"] += 75
        player["greater health potions"] += 1
        print("You discovered a Treasure Chest!")
        print("You received 75 Gold and 1 Greater Health Potion!")

    else:
        print("Nothing happened!")

    print("\n--- Current Inventory ---")
    print("Gold:", player["gold"])
    print("Health Potions:", player["health potions"])
    print("Greater Health Potions:", player["greater health potions"])
    print("Mana Potions:", player["mana potions"])


def explore_location():
    while True:
        print("\n===== EXPLORATION =====")
        print("1. Village (Safe)")
        print("2. Dark Forest (A bit risky, but rewarding)")
        print("3. Dungeon (High risk, high reward)")
        print("4. Return to Main Menu")
        
        choice = input("Choose your location (1-4): ")
        
        if choice == "1":
            print("\nYou are now in the Village!")
            random_event("Village")

        elif choice == "2":
            print("\nYou entered the Dark Forest!")
            random_event("Dark Forest")

        elif choice == "3":
            print("\nYou entered the Dungeon!")
            random_event("Dungeon")

        elif choice == "4":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice!")


explore_location()
