
# ==========================================
# CHARACTER.PY
# Character Creation and Status
# ==========================================


# FUNCTION 1: CREATE CHARACTER

def create_character(name, character_class):

    # Set character attributes based on class

    if character_class == "Warrior":
        hp = 120
        attack = 20
        defense = 15

    elif character_class == "Mage":
        hp = 80
        attack = 30
        defense = 8

    elif character_class == "Archer":
        hp = 100
        attack = 25
        defense = 10

    else:
        print("Invalid character class!")
        return None

    # Store character information in dictionary

    player = {
        "name": name,
        "class": character_class,
        "hp": hp,
        "max_hp": hp,
        "attack": attack,
        "defense": defense,
        "level": 1,
        "exp": 0,
        "gold": 50,
        "inventory": ["Health Potion"],
        "weapon": "Basic Weapon",
        "armor": "Basic Armor",
        "location": "Village",
        "quests": {}
    }

    print("\nCharacter created successfully!")

    return player


# FUNCTION 2: DISPLAY STATUS

def display_status(player):

    if player is None:
        print("No character available.")
        return

    print("\n========== CHARACTER STATUS ==========")

    print("Name       :", player["name"])
    print("Class      :", player["class"])
    print("Level      :", player["level"])
    print("HP         :", player["hp"], "/", player["max_hp"])
    print("Attack     :", player["attack"])
    print("Defense    :", player["defense"])
    print("EXP        :", player["exp"])
    print("Gold       :", player["gold"])
    print("Weapon     :", player["weapon"])
    print("Armor      :", player["armor"])
    print("Location   :", player["location"])

    print("\nInventory:")

    for item in player["inventory"]:
        print("-", item)

    print("======================================")
