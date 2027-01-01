import loading

loader = loading.Loader("Importing code...", "", 0.05).start()

import os
import sys
import json
import random
import pathlib
import argparse
from datetime import datetime

import quiz
import plotting
import validate
import sync_stats
import hint_system
import clear_screen
import flip_flashcard_file

loader.stop()


"""
CONVENTIONS:

a variable starting with `p_...` denotes a parameter, not a pointer
A "session" is one completion of all the flash cards from a file.
    A completed session means you've answered all the cards correctly once.
"""


def initialize_stats():
    initial_data = {
            "initialized": True,
            "lifetime_correct_answers": 0,
            "lifetime_incorrect_answers": 0,
            "sessions_per_day": {},
            "cards_per_day": {}
            }
    if not os.path.exists("stats/lifetime_stats.json"):
        with open("stats/lifetime_stats.json", "w") as f:
             json.dump(initial_data, f, indent=4)
    elif os.path.exists("stats/lifetime_stats.json"):
        # if the file exists but is empty, initialise the data
        if os.stat("stats/lifetime_stats.json").st_size == 0:
            with open("stats/lifetime_stats.json", "w") as f:
                 json.dump(initial_data, f, indent=4)


def render_cards(file_path: str) -> dict:
    rendered_cards = {}

    if validate.validate_file(file_path):
        with open(file_path, "r") as f:
            for line in f:
                if line.strip() == "" or line[0] == "#":
                    pass
                else:
                    key, value = line.strip().split("|")
                    rendered_cards[key.strip()] = value.strip()

        # return this as the dictionary of prompts and answers
        # e.g: "hello": "hola",
        # the key is on the left, its corresponding value is on the right
        return rendered_cards  # this is a dict
    else:
        raise ValueError("Cards are not correctly formatted, or file does not exist. See above message to fix.")


# main() handles command line arguments
# needed for value checking and presence checking of the command line args
def main():

    initialize_stats()

    # order of arguments:
    # help/main.py/bar-chart
    # file path to file containing prompts,
    # difficulty,
    # randomize cards,
    # switch prompt and answer

    parser = argparse.ArgumentParser(prog="main.py",
                                     description="Quizlet Write my version <https://github.com/RubberDuckCollector/quizlet-write> (name may change)",
                                     epilog="Made for flash card revision. Recommended for short answers, but works with any text-based prompts and answer. Remember to not move where the flash cards are stored while the program is running.")
    # add optional arguments
    parser.add_argument("--explain_app_usage", action="store_true", help="Gives a walkthrough of the average user's interactions with the program")
    parser.add_argument("--technical_explanation", action="store_true", help="Gives a walkthrough of how the program works")
    # bar charts
    parser.add_argument("--make", choices=["session_bar_chart", "flashcard_bar_chart"], help="Generates a bar chart of the sessions OR flash cards done on each day")
    parser.add_argument("--test", action="store_true", help="Enabling this will make the stat collection functionality NOT work, But the program will still function as normal")
    parser.add_argument("--flip", type=pathlib.Path, help="Swaps the prompts and answers in a file and outputs it in a new file")
    parser.add_argument("--sync", action="store_true", help="Collects data in PROJECT_ROOT/stats/records/ and makes overwrites that data to PROJECT_ROOT/stats/lifetime_stats.json to fix parity issues")
    parser.add_argument("--hide-inputs", action="store_true", help="Hides your inputs when you type.")

    """
    `nargs="?"`: makes the positional argument optional.
    usually positional arguments are required but sometimes they have to change to
    accommodate the optional arguments.
    PREVIOUS ERROR: argparse didn't let the optional arguments because it was expecting
    positional arguments before even considering optional ones.

    `default=None`: if the user doesn't provide an argument in that place, it wil default to None.
    this is used to better keep track of what's going on with the positional arguments.
    since None is different to emtpy string/0 value it gives me more immediate information about
    how the program is behaving
    """
    # add positional arguments
    # nargs="?" overrides their default behaviour and makes them optional
    # they will only be optional temporarily, and will be handled (manually) as usual later
    parser.add_argument("flashcard_file_path", nargs="?", default=None, help="This is a relative or absolute file path to a text file containing the flash cards you want to use", type=str)
    parser.add_argument("difficulty", nargs="?", default=None, help="Difficulty of the quiz", type=str)
    parser.add_argument("randomize", nargs="?", default=None, help="How you want to randomise the flash cards in the quiz", type=str)
    parser.add_argument("flip_cards", nargs="?", default=None, help="Wether or not you want to 'flip the cards over' and answer with the prompt instead.", type=str)

    # if sys.argv only contains `main.py`
    # print help and halt program execution
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_intermixed_args()

    if args.explain_app_usage:
        print("explain app usage - import commands.py (write long things in there)")
        sys.exit(0)
    elif args.technical_explanation:
        print("technical explanation - commands.py")
        sys.exit(0)
    elif args.make == "session_bar_chart":
        print(plotting.make_session_bar_chart())
        sys.exit(0)
    elif args.make == "flashcard_bar_chart":
        print(plotting.make_flashcard_bar_chart())
        sys.exit(0)
    elif args.flip:
        print(flip_flashcard_file.flip_flashcard_file(args.flip))
        sys.exit(0)
    elif args.sync:
        if sync_stats.sync():  # this runs the function and evaluates its output (it has a bool output)
            print(f"Stats synced to {os.getcwd()}/stats/lifetime_stats.json successfully.")
        sys.exit(0)

    required_args = {
        'flashcard_file_path': args.flashcard_file_path,
        'difficulty': args.difficulty,
        'randomize': args.randomize,
        'flip_cards': args.flip_cards
    }

    # makes a list of all missing arguments
    # uses the fact that if they aren't present, the list comp looks for None associated with its name
    missing_required_args = [arg_name for arg_name, value in required_args.items() if value is None]

    if missing_required_args:
        parser.error(f"Missing required positional argument(s): {missing_required_args}")

    if args.difficulty in hint_system.VALID_DIFFICULTIES:
        pass
    else:
        print("Error: difficulty selection can only be one of: easy | normal | hard | hard-with-spaces | very-hard | random-char")
        return

    print("Rendering cards...")
    cards = render_cards(args.flashcard_file_path)

    # will be handled in quiz()
    match args.randomize:
        case "rand-once":
            # randomize only at the start of the session
            items = list(cards.items())
            random.shuffle(items)
            cards = dict(items)
        case "rand-every-round":
            # randomize after the end of every round 
            items = list(cards.items())
            random.shuffle(items)
            cards = dict(items)
            pass
        case "no-rand":
            # don't randomize, pass as the cards can be used as-is
            pass
        case _:
            print("Error: randomize setting can only be one of: rand-once | no-rand | rand-every-round")
            return

    match args.flip_cards:
        case "flip":
            # switch prompts and answers
            cards = {v: k for k, v in cards.items()}
            args.flip_cards = True  # change the value from a string to a bool for easier processing in session stats collection later
        case "no-flip":
            # good to go, use cards as-is
            args.flip_cards = False
            pass
        case _:
            print("Error: flip setting can only be one of: flip | no-flip")
            return

    clear_screen.clear_screen()
    # just before the session starts, find out when that is so it can be added to the session's file name
    start_time = str(datetime.now())
    quiz.quiz(cards, args, start_time)


if __name__ == '__main__':
    main()
