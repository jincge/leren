import random

franse_woorden ={
    'ik': 'je',
    'jij': 'tu',
    'hij': 'il',
    'zij': 'elle',
    'het': 'elle'
}

def van_nederlands_naar_frans():
    woorden = list(franse_woorden.keys())
    random.shuffle(woorden)
    incorrecte_antwoorden= list(woorden)
    for nedelandse_woord in woorden:
        fr = input(f"wat betekent {nedelandse_woord}?\n")
        if fr == franse_woorden[nedelandse_woord]:
            print('goed gedaan!')
            incorrecte_antwoorden.remove(nedelandse_woord)
        else:
            print('dat is niet goed!')
    print(incorrecte_antwoorden)
van_nederlands_naar_frans()
