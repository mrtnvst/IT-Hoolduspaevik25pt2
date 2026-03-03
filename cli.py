from models.log_entry import LogEntry


def print_table(entries):
    if not entries:
        print("\n--- Kirjeid ei leitud ---")
        return

    print("\n" + "=" * 105)
    print(f"{'ID':<4} | {'Aeg':<19} | {'Olek':<7} | {'Pealkiri':<20} | {'Kirjeldus'}")
    print("-" * 105)

    for e in entries:
        # Lühendame tekste, et tabel püsiks loetav
        desc = (e.description[:42] + "...") if len(e.description) > 45 else e.description
        title = (e.title[:17] + "...") if len(e.title) > 20 else e.title
        print(f"{e.entry_id:<4} | {e.created_at} | {e.status:<7} | {title:<20} | {desc}")
    print("=" * 105)


def run_cli(book):
    while True:
        print("\n/// IT-MLog Menüü ///")
        print("1. Lisa uus kirje")
        print("2. Kuva kõik kirjed")
        print("3. Otsi märksõnaga")
        print("4. Muuda kirje staatust")
        print("5. Kustuta kirje")
        print("6. Salvesta andmed")
        print("7. Import CSV failist")
        print("8. Välju programmist")

        choice = input("\nVali (1-8): ")

        if choice == "1":
            t = input("Pealkiri: ")
            d = input("Kirjeldus: ")
            valid, msg = LogEntry.validate(t, d)
            if valid:
                book.add_entry(t, d)
                print("Lisatud!")
            else:
                print(f"Viga: {msg}")

        elif choice == "2":
            print_table(book.entries)

        elif choice == "3":
            s = input("Otsisõna: ")
            print_table(book.find_entries(s))

        elif choice == "4":
            # Näitame nimekirja enne ID küsimist
            print_table(book.entries)
            idx = input("\nSisesta ID, mille staatust muuta: ")
            if idx.isdigit() and book.change_status(int(idx)):
                print("Staatus muudetud!")
            else:
                print("Viga! ID-d ei leitud või sisend vigane.")

        elif choice == "5":
            # Näitame nimekirja ka enne kustutamist
            print_table(book.entries)
            idx = input("\nSisesta ID, mida soovid kustutada: ")
            if idx.isdigit():
                book.delete_entry(int(idx))
                print("Kirje eemaldatud (kui ID eksisteeris).")
            else:
                print("Viga! Sisesta number.")

        elif choice == "6":
            book.save_to_json()
            print("Andmed salvestatud faili!")

        elif choice == "7":
            f_name = input("Faili nimi (nt sample_import.csv): ")
            print(book.import_from_csv(f_name))

        elif choice == "8":
            print("Programmi sulgemine...")
            book.save_to_json()  # Igaks juhuks salvestame ka väljudes
            break

        else:
            print("Tundmatu valik, proovi uuesti.")

        input("\nJätkamiseks vajuta Enter...")