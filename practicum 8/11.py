cities = input().lower().split()
for i in range(len(cities) - 1):
    if cities[i][-1] != cities[i + 1][0]:
        if i % 2 == 0:
            print('Petr is win')
        else:
            print('Vasya is win')
        break
    else:
        if len(cities) % 2 == 0:
            print('Vasya is win')
            break
        else:
            print('Petr is win')
            break