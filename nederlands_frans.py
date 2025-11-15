woorden ={ 'ik': 'je',
          'jij': 'te',
          'hij': 'il'}



for nedelandse_woord in woorden:
    nl = input(f"wat betekent {woorden[nedelandse_woord]}?")
    if nl == nedelandse_woord:
        print('goed gedaan!')
    else:
        print('dat is niet goed!')