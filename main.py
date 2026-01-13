from app.hello import run_hello
from app.ticket_split import run_ticket_split_demo
from app.sum_two_numbers import run_sum_two_numbers
from app.jacket_discount import run_jacket_discount
from app.travel_time import run_travel_time
from app.pythagoras import run_pythagoras
from app.dates import run_dates


def main() -> None:
    print("Välj uppgift:")
    print("1) Hello world")
    print("2) Ticket split (debug-uppgift)")
    print("3) Summa av två heltal")
    print("4) Jacka rea")
    print("5) Restid Sthlm–Gbg")
    print("6) Pythagoras")
    print("7) Datum idag + om 7 dagar")
    choice = input("Val: ").strip()

    if choice == "1":
        run_hello()
    elif choice == "2":
        run_ticket_split_demo()
    elif choice == "3":
        run_sum_two_numbers()
    elif choice == "4":
        run_jacket_discount()
    elif choice == "5":
        run_travel_time()
    elif choice == "6":
        run_pythagoras()
    elif choice == "7":
        run_dates()
    else:
        print("Ogiltigt val.")


if __name__ == "__main__":
    main()