def main():
    required_permissions = {"read", "write", "execute"}
    user_permissions = {"read", "write"}

    # Sprawdzenie, czy wszystkie wymagane uprawnienia są w posiadaniu użytkownika
    has_permissions = required_permissions.issubset(user_permissions)

    print(has_permissions)

if __name__ == "__main__":
    main()