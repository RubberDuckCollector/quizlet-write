import random

def main():
    user_input: str = ""
    round_counter: int = 2
    user_input = input()

    while True:
        if user_input == "!":
            round_counter += 1
        rand_chance = random.random() * 100
        print(f"Round {round_counter}")
        chance_yes = 100*(1/round_counter)
        print(rand_chance)
        print(chance_yes)

        if rand_chance <= chance_yes:
            print("True")
        else:
            print("False")

        user_input = input()




if __name__ == "__main__":
    main()
