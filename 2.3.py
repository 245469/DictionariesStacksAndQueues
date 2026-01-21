def main():
    all_students = {"Alice", "John", "Sara", "Bob"}
    attended_students = {"Alice", "Bob"}

    # Różnica zbiorów – uczniowie nieobecni
    absent_students = all_students - attended_students

    print("Nieobecni uczniowie:", absent_students)

if __name__ == "__main__":
    main()