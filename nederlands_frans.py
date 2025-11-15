import random

franse_woorden ={
    'ik': 'je',
    'jij': 'tu',
    'hij': 'il',
    'zij': 'elle',
    'het': 'elle'
}

def van_nederlands_naar_frans():
    incorrecte_antwoorden= list(franse_woorden.keys())
    while incorrecte_antwoorden:
        woorden = list(incorrecte_antwoorden)
        random.shuffle(woorden)
        for nedelandse_woord in woorden:
            fr = input(f"wat betekent {nedelandse_woord}?\n")
            if fr == franse_woorden[nedelandse_woord]:
                print('goed gedaan!')
                incorrecte_antwoorden.remove(nedelandse_woord)
            else:
                print('dat is niet goed!')
        print("de volgende worden zijn niet correct:" , incorrecte_antwoorden)

van_nederlands_naar_frans()
