
import random   


MAX_LINES = 3 #global constant
MAX_BET = 100
MIN_BET = 1

ROWS =3
COLS =3

Symbol_count = {
    "A":2,
    "B":4,
    "C":6,  
    "D":8
}

Symbol_value = {
    "A":5,
    "B":4,
    "C":3,  
    "D":2
}

def check_winings(columns, lines, bet, values):
    winnings = 0
    winning_line = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_line.append(line + 1)
    
    return winnings, winning_line


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, Symbol_count in symbols.items():
        for _ in range(Symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        
        columns.append(column)

    return columns

def print_slot_machines(columns):
    for row in range(len(columns[0])):
        for i,column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row],"|", end =" | ")
            else:
                print(column[row], end ="")
        
        print()


def deposit():
    while True:
        amount = input("What would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("amount must be greater then 0.")
        else:   
            print("Please enter a number.")

    return amount

def get_num_of_lines():
    while True:
        lines = input("Enter the number of lines to bet on (1-" + str(MAX_LINES) +")")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES :
                break
            else:
                print("Enter the valid number of lines.")
        else:
            print("please enter a number")
    return lines

def get_bet():
    while True:
        amount = input("What whould you like to bet on each line? $ ")
        if amount.isdigit():
            amount = int(amount)

            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} and ${MAX_BET}.")
        else:
            print("please enter a number")
    
    return amount


def spin(balance):
    lines = get_num_of_lines()
    while True:
        bet = get_bet()
        totol_bet = bet * lines
        if totol_bet > balance:
            print(f"you do not have enought balance to palce a bet. Your current balance is {balance}")
        else:
            break
    print(f"you are betting ${bet} on {lines} lines. Total bet ${totol_bet}")   

    slots = get_slot_machine_spin(ROWS,COLS,Symbol_count)
    print_slot_machines(slots)

    winnings,winning_line =  check_winings(slots, lines, bet, Symbol_value)

    print(f"You won {winnings}.")
    print(f"You won on lines:   ", *winning_line)

    return winnings - totol_bet


def main():
    balance = deposit()
    while True:
        print(f"current balance is ${balance}")
        answer = input("press enter to spin (q to quit) : ")
        if answer == 'q':
            break
        balance += spin(balance)

    print(f"you left with ${balance}")



main()