
# ==========================================
# SAVE_SYSTEM.PY
# Game Save Management (CRUD)
# ==========================================

import json
import os

SAVE_FILE = "player_data.json"


# FUNCTION 3: SAVE GAME (CREATE / UPDATE)

def save_game(player):

    try:

        # Check whether save file exists

        if os.path.exists(SAVE_FILE):

            with open(SAVE_FILE, "r") as file:
                all_players = json.load(file)

        else:
            all_players = {}

        # Save or update player information

        all_players[player["name"]] = player

        # Write data into JSON file

        with open(SAVE_FILE, "w") as file:
            json.dump(all_players, file, indent=4)

        print("\nGame saved successfully!")

        return True

    except (OSError, json.JSONDecodeError) as error:

        print("Error saving game:", error)

        return False


# FUNCTION 4: LOAD GAME (READ)

def load_game(player_name):

    try:

        # Check whether save file exists

        if not os.path.exists(SAVE_FILE):

            print("\nNo saved game found!")

            return None

        # Read player data

        with open(SAVE_FILE, "r") as file:
            all_players = json.load(file)

        # Check whether player exists

        if player_name in all_players:

            player = all_players[player_name]

            print("\nGame loaded successfully!")

            return player

        else:

            print("\nCharacter not found!")

            return None

    except (OSError, json.JSONDecodeError):

        print("\nUnable to read save file!")

        return None


# FUNCTION 5: DELETE SAVE (DELETE)

def delete_save(player_name):

    try:

        # Check whether save file exists

        if not os.path.exists(SAVE_FILE):

            print("\nNo save file found!")

            return False

        # Read existing player data

        with open(SAVE_FILE, "r") as file:
            all_players = json.load(file)

        # Check whether player exists

        if player_name in all_players:

            # Delete selected player

            del all_players[player_name]

            # Update JSON file

            with open(SAVE_FILE, "w") as file:
                json.dump(all_players, file, indent=4)

            print("\nSave deleted successfully!")

            return True

        else:

            print("\nCharacter not found!")

            return False

    except (OSError, json.JSONDecodeError):

        print("\nUnable to delete save!")

        return False
