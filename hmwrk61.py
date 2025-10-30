user = {'Оля': '18-25', 'Світлана': '10-15', 'Поліна': '95-156'}
ask = input('Введіть ваше імя: ')

def list_checker(user, ask):
    if ask not in user:
        raise TypeError(f'Немає такого імені у списку')
    else:
        return f'Ваша вікова група, {ask}: {user[ask]}'
    
try:
    print(list_checker(user, ask))
except TypeError as e:
    print(e)