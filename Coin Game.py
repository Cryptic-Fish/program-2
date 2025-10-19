#Gregory Mertens CIT 144
#Sept. 8th 2025
#Program for Program 2 Assignment
#Program that presents a combo of random
#coins to the user and requests the total of the coins.
#Code not copied from any other individual or website.

#AI assistance used to troubleshoot errors

#import libraries
import random
#set def to give user instructions to program.
def my_intro():
    print("Welcome to the Coin Game!")
    print("I will present you with a handful of coins from my pocket.")
    print("There could be 2, 3, or 4 coins!")
    print("Add up the coins, and enter the total!")
    print("The values of the coins are as follows:")
    print("Quarter = 25, Dime = 10, Nickel = 5, Penny = 1.")

#assign values to coins
def coin_values():
    return {'penny': 1, 'nickel': 5, 'dime': 10, 'quarter': 25}

#set def for random coins to display
def random_coin():
    return random.choice(list(coin_values().keys()))

#set def for coin total
def random_coin_total():
    return random.randint(2, 4)

#set def for the total of the coins to be added
def coin_total(coins):
    return sum(coin_values()[coin] for coin in coins)

#set def to present corrent answer upon user entering incorrect answer
def coin_equation(coins):
    coin_vals = coin_values()
    #get the value of each coin in order
    values = [str(coin_vals[coin]) for coin in coins]
    total = coin_total(coins)
    return f"{' + '.join(values)} = {total}"
#ai assistance used to convert to numeric value of coins vs listing coins by name

#def random correct response
def responce():
    return{'Great job!', 'Fantastic!', 'Outstanding!', 'Right on Target!'}

#def return random response
def random_responce():
    return random.choice(list(responce()))

#def incorrect response
def incorrect_responce():
    return{'Wrongo!', 'Nuh uh!', 'Try again!', 'Not this time!'}
#def return random incorrect response
def random_incorrect():
    return random.choice(list(incorrect_responce()))





#def main program
def main():
    my_intro()
    while True:
        coins = [random_coin() for _ in range(random_coin_total())]
        print(f"Coins: {', '.join(coins)}")

        while True:
            try:
                user_total = int(input("Enter the total value of the coins: "))
                break
            except ValueError:
                print("Invalid input. Please enter a numeric value for the total.")

        if user_total == coin_total(coins):
            print(random_responce())
        else:
            print(f"{random_incorrect()} The correct answer is: {coin_equation(coins)}")

        while True:
            choice = input("Would you like to play again? (yes/no): ").strip().lower()
            if choice == 'yes':
                break
            elif choice == 'no':
                print("Thank you for playing!")
                return
            else:
                print("Invalid input. Please type 'yes' or 'no'.")









main()
