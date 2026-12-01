def read_lines_from_file(filename):
    """Зчитує непорожні рядки з файлу, обрізаючи символи переносу рядка."""
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def is_valid_email(email):
    """Базова перевірка: наявність '@' та '.' після '@'."""
    if "@" not in email:
        return False
    _, domain_part = email.split("@", 1)
    return "." in domain_part


def main():
    source_file = "emails.txt"

    # 1–2. Читання та виведення email-адрес з emails.txt
    try:
        emails = read_lines_from_file(source_file)
        print(f"Список email-адрес із файлу '{source_file}':")
        for idx, email in enumerate(emails, start=1):
            print(f"  {idx}. {email}")
    except FileNotFoundError:
        print(f"Помилка: Файл '{source_file}' не знайдено!")
        return
    except IOError as e:
        print(f"Помилка читання файлу '{source_file}': {e}")
        return

    print("\n" + "-" * 40 + "\n")

    # 3. Запит домену та запис адрес з цього домену у emails_by_domain.txt
    target_domain = input("Введіть домен для фільтрації (наприклад, gmail.com): ").strip().lower()
    # На випадок, якщо користувач ввів '@gmail.com'
    if target_domain.startswith("@"):
        target_domain = target_domain[1:]

    matched_by_domain = []
    for email in emails:
        if "@" in email:
            email_domain = email.split("@", 1)[1].strip().lower()
            if email_domain == target_domain:
                matched_by_domain.append(email)

    output_domain_file = "emails_by_domain.txt"
    try:
        with open(output_domain_file, "w", encoding="utf-8") as out_file:
            for email in matched_by_domain:
                out_file.write(email + "\n")
        print(
            f"Знайдено адрес з доменом '{target_domain}': {len(matched_by_domain)}. "
            f"Результат записано у '{output_domain_file}'."
        )
    except IOError as e:
        print(f"Помилка запису у файл '{output_domain_file}': {e}")

    print("\n" + "-" * 40 + "\n")

    # 4–5. Запит імені файлу, видалення невалідних email (без '@' та '.') та виведення результату
    custom_filename = input("Введіть ім'я файлу для перевірки та очищення email: ").strip()

    try:
        custom_emails = read_lines_from_file(custom_filename)
        valid_emails = [email for email in custom_emails if is_valid_email(email)]

        print(f"\nВалідні email-адреси з файлу '{custom_filename}':")
        if valid_emails:
            for email in valid_emails:
                print(f"  - {email}")
        else:
            print("  Валідних адрес не знайдено.")
    except FileNotFoundError:
        print(f"Помилка: Файл '{custom_filename}' не знайдено!")
    except IOError as e:
        print(f"Помилка роботи з файлом '{custom_filename}': {e}")


if __name__ == "__main__":
    main()