import random 

def spin_row():
    symbole = ["🧀","🍋","🍒","✨","🔔"]
    
    return [random.choice(symbole) for symbol in range(3) ]

def print_row(TRow):
    print(" | ".join(TRow))

def get_payout(row,bet):
    if row[0]== row[1] == row[2]:
        return bet * 4
    else: 
        return 0

def main():
    balence = 100
    print("_____________________")
    print(" ")
    print("this is your sambols 🧀🍋🍒✨🔔")
    print("------------------------------")
    print(f"this your balence {balence}")
    print("------------------------------")
    
    while balence > 0 :

        bet = input("entre your amount  bet : ")

        if not bet.isdigit():
            print("not valide please entre num ")
            continue

        bet = int(bet)

        if bet > balence:
            print("the bet most be less than balence")
            continue

        if bet <= 0:
            print("bet most be greater than 0")
            continue

        balence -= bet
        print(balence)
        row = spin_row()
        print_row(row)
        payout = get_payout(row,bet)

        if payout > 0 :
            
            print("*******************")
            print(f"you won ${payout}")
            print("*******************")
            
        else: 
            print("you been lost try again")
        balence += payout

        if payout > 0:
            play = input("do you want to complet press any botten  to stop n: ")
            if play.lower() == "n":
                print(f"this your balence you can take it {balence}")
            else: 
                continue


if __name__ == "__main__":
    main()


