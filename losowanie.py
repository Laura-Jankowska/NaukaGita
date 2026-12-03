
#2. gra losuje liczbe od 1 do 100, gracz podaje liczbe i gra mówi czy liczba jest większa czy mniejsza,
# na koniec podaj info "wygrałeś" jesłi gracz zgadnie liczbę 

from random import random

numer = random.randint (1, 100)


while numer != numergracza:

    numergracza = int(input("Podaj liczbę: "))
    if numergracza < numer:
       print ("Twoja liczba jest mniejsza od wylosowanej")
    elif numergracza > numer:
        print ("Twoja liczba jest większa od wylosowanej")
    else:
        print ("Wygrałeś!")
