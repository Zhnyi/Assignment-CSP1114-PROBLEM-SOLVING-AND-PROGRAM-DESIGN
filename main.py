
# ==========================================
# MAIN.PY
# Main Menu and Game Control
# ==========================================

from character import create_character, display_status

import json
import re
from pathlib import Path


SAVE_DIRECTORY = Path(__file__).resolve().parent / "saves"


def _save_path(player_name):
    safe_name = re.sub(r"[^A-Za-z0-9_-]", "_", player_name.strip())
    if not safe_name:
        return None
    return SAVE_DIRECTORY / f"{safe_name}.json"


def save_game(player):
    save_path = _save_path(player.get("name", ""))
    if save_path is None:
        print("Unable to save: character name is empty.")
        return

    SAVE_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with save_path.open("w", encoding="utf-8") as save_file:
        json.dump(player, save_file, indent=2)
    print("Game saved successfully.")


def load_game(player_name):
    save_path = _save_path(player_name)
    if save_path is None or not save_path.is_file():
        print("Save file not found.")
        return None

    try:
        with save_path.open("r", encoding="utf-8") as save_file:
            player = json.load(save_file)
    except (OSError, json.JSONDecodeError):
        print("Unable to load save file.")
        return None

    print("Game loaded successfully.")
    return player


def delete_save(player_name):
    save_path = _save_path(player_name)
    if save_path is None or not save_path.is_file():
        print("Save file not found.")
        return

    save_path.unlink()
    print("Save deleted successfully.")


# FUNCTION 6: MAIN MENU

def main_menu():

    while True:

        print("\n===================================")
        print("  LEGENDS OF THE LOST KINGDOM")
        print("===================================")

        print("1. New Game")
        print("2. Load Game")
        print("3. Delete Save")
        print("4. Exit Game")

        print("===================================")

        choice = input("Enter your choice (1-4): ")

        if choice in ["1", "2", "3", "4"]:

            return int(choice)

        else:

            print("\nInvalid choice! Please enter 1-4.")


# MAIN PROGRAM

def main():

    current_player = None

    while True:

        choice = main_menu()

        # OPTION 1: NEW GAME

        if choice == 1:

            print("\n========== CREATE CHARACTER ==========")

            name = input("Enter character name: ").strip()

            if name == "":
                print("Name cannot be empty!")
                continue

            print("\nChoose Character Class:")

            print("1. Warrior")
            print("2. Mage")
            print("3. Archer")

            class_choice = input("Enter choice (1-3): ")

            if class_choice == "1":
                character_class = "Warrior"

            elif class_choice == "2":
                character_class = "Mage"

            elif class_choice == "3":
                character_class = "Archer"

            else:
                print("Invalid character class!")
                continue

            # Create new character

            current_player = create_character(
                name, character_class
            )

            if current_player is not None:

                display_status(current_player)

                save_game(current_player)

        # OPTION 2: LOAD GAME

        elif choice == 2:

            player_name = input(
                "Enter character name to load: "
            ).strip()

            current_player = load_game(player_name)

            if current_player is not None:

                display_status(current_player)

        # OPTION 3: DELETE SAVE

        elif choice == 3:

            player_name = input(
                "Enter character name to delete: "
            ).strip()

            confirm = input(
                "Are you sure? (Y/N): "
            ).upper()

            if confirm == "Y":

                delete_save(player_name)

                # Clear current player if same save is deleted

                if (current_player is not None
                        and current_player["name"] == player_name):

                    current_player = None

            else:

                print("Delete cancelled.")

        # OPTION 4: EXIT GAME

        elif choice == 4:

            print("\nThank you for playing!")

            print("Goodbye, Adventurer!")

            break


# RUN THE PROGRAM

if __name__ == "__main__":

    main()
