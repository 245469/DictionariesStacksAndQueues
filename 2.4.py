def main():
    emails_received = {"john@example.com", "spam1@example.com", "spam2@example.com", "jane@example.com"}
    spam_list = {"spam1@example.com", "spam2@example.com"}

    # Przecięcie zbiorów – znajdowanie spamowych emaili
    spam_emails = emails_received & spam_list

    print("Spam emails:", spam_emails)

if __name__ == "__main__":
    main()