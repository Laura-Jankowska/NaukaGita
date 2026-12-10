#zadanie

def sila_hasla(haslo):
    if len(haslo) < 8:
        return "slabe"
    elif len(haslo) < 12:
        return "średnie"
    else:
        return "silne"

input_haslo = input("Podaj hasło: ")
print(sila_hasla(input_haslo))