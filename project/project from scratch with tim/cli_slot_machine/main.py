import random

MAX_AMOUNT = 100
MIN_AMOUNT = 1
MAX_LINES = 3
ROWS = 3
COLS = 3
select_symbols ={
    "A" : 2,
    "B" : 3,
    "C" : 4,
    "D" : 6
}
symbol_value = {
    "A" : 5,
    "B" : 4,
    "C" : 3,
    "D" : 2
}

def check_winnings(columns, lines, bet, values):
    winning = 0 
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winning  += values[symbol] * bet
            winning_lines.append(line + 1)
    return winning, winning_lines

def get_slot_machine_spinning(rows, cols, symbols_dir):
    symbols = []
    for symbol, symbol_value in symbols_dir.items():
        for _ in range(symbol_value):
            symbols.append(symbol)
    columns = []
    for _ in range(cols):
        current_symbols =   symbols[:]
        column = []
        for _ in range(rows): 
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)
    return columns

def print_slot_machine_grid(columns):
    rows = len(columns[0])

    for r in range(rows):
        for c in range(len(columns)):
            print(columns[c][r], end=" | ")
        print()



def deposit():
    while True:
        amount = input("please enter the ampunt to deposit: $")
        if amount.isdigit():
            amount = int(amount)
            print(f"your balance is {amount}")
            if amount > 0:
                break
            else: 
                print("the amount must be greater than zero")
        else:
            print("The amount must be a number")
    return amount

def get_lines():
    while True:
        line = input(f"please enter the line to bet on (1 - {MAX_LINES}): ")
        if line.isdigit():
            line = int(line)
            print(f"your selected line is {line}")
            if 1 <= line <= MAX_LINES: 
                break
            else:
                print(f"the line must be within 1 to {MAX_LINES}")
        else:
            print("The line must be a number")
    return line

def get_bet():
    while True:
        amount = input(f"please enter the amount for betting: $")
        if amount.isdigit():
            amount = int(amount)
            print(MIN_AMOUNT, amount, MAX_AMOUNT)
            if MIN_AMOUNT <= amount <= MAX_AMOUNT:
                print(f"Your bet amount is {amount}")
                return amount
            else:
                print(f"The amount must be within {MIN_AMOUNT} to {MAX_AMOUNT}")
        else:
            print("The amount must be a number")

def spin_game(balance):
    lines = get_lines()
    bet = get_bet()
    total_bet = lines * bet
    while True:
        if total_bet > balance:
            print("You do not have sufficient balance to make this bet")
            return
        else:
            print(f"Your bet for {total_bet} is secured on line {lines}")
            break
    grid_slot = get_slot_machine_spinning(ROWS, COLS, select_symbols)
    print_slot_machine_grid(grid_slot)
    winning, winning_lines = check_winnings(grid_slot, lines, bet, symbol_value)
    print(f" you won ${winning}")
    print(f" you won on lines:", *winning_lines)
    return winning - total_bet

def main():
    balance = deposit()
    while True:
        print(f"current balance is ${balance}")
        answer =  input("press enter to run (q to quit)")
        if answer == "q":
            break
        balance += spin_game(balance)
    print(f"you are left with {balance}")

main()