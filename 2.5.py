def main():
    contacts_A = {"john@example.com", "alice@example.com", "bob@example.com"}
    contacts_B = {"bob@example.com", "michael@example.com", "sara@example.com"}

    # Łączenie zbiorów i usuwanie duplikatów
    merged_contacts = contacts_A | contacts_B 

    print("Merged contacts:", merged_contacts)

if __name__ == "__main__":
    main()