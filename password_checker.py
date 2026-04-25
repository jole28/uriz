from colorama import Fore, Style, init

init(autoreset=True)

def check_password_strength(password):
    length_ok = len(password) >= 8
    has_number = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_special = any(not char.isalnum() for char in password)

    score = 0

    if length_ok:
        score += 1
    if has_number:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_special:
        score += 1

    if score <= 2:
        return "Weak", Fore.RED, "Dodajte najmanje 8 karaktera, brojeve i specijalne znakove."
    elif score <= 4:
        return "Medium", Fore.YELLOW, "Lozinka je solidna, ali dodajte specijalni znak ili veliko slovo."
    else:
        return "Strong", Fore.GREEN, "Lozinka je jaka. Nastavite da koristite kombinaciju slova, brojeva i znakova."


password = input("Unesite lozinku: ")

strength, color, advice = check_password_strength(password)

print(color + "Ocena lozinke: " + strength + Style.RESET_ALL)
print("Savet: " + advice)