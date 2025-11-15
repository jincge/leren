import random

franse_woorden ={
    'ik': 'je',
    'jij': 'tu',
    'hij': 'il',
    'zij': 'elle',
    'het': 'elle'
}


def van_frans_naar_nederlands():
    woorden = list(franse_woorden.keys())
    random.shuffle(woorden)
    for nedelandse_woord in woorden:
        nl = input(f"wat betekent {franse_woorden[nedelandse_woord]}?")
        if nl == nedelandse_woord:
            print('goed gedaan!')
        else:
            print('dat is niet goed!')


def van_nederlands_naar_frans():
    woorden = list(franse_woorden.keys())
    random.shuffle(woorden)
    for nedelandse_woord in woorden:
        fr = input(f"wat betekent {nedelandse_woord}?\n")
        if fr == franse_woorden[nedelandse_woord]:
            print('goed gedaan!')
        else:
            print('dat is niet goed!')

van_nederlands_naar_frans()
