from models.log_entry import LogEntry

def print_table(entries):
    if not entries:
        print("\n--- Kirjeid ei leitud ---")
        return

    print("\n" + "=" * 105)
    print(f"{'ID':<4} | {'Aeg':<19} | {'Olek':<7} | {'Pealkiri':<20} | {'Kirjeldus'}")
    print("-" * 105)

    for e in entries:
        desc = (e.description[:42] + "...") if len(e.description) > 45 else e.description
        title = (e.title[:17] + "...") if len(e.title) > 20 else e.title
        print(f"{e.entry_id:<4} | {e.created_at} | {e.status:<7} | {title:<20} | {desc}")
    print("=" * 105)

def run_cli(book):
    while True:
        print("\n/// Valikud - CLI ///")
        print("1. Lisa uus |"
              " 2. Kuva kõik |"
              " 3. Otsi |"
              " 4. Muuda staatust |"
              " 5. Kustuta |"
              " 6. Salvesta |"
              " 7. Import")
        choice = input("\nVali (1-7): ")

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
            idx = input("ID: ")
            if idx.isdigit() and book.change_status(int(idx)):
                print("Muudetud!")
            else: print("Viga!")
        elif choice == "7":
            f_name = input("Faili nimi (nt sample_import.csv): ")
            print(book.import_from_csv(f_name))
        elif choice == "6":
            book.save_to_json()
            break
        input("\nVajuta Enter...")