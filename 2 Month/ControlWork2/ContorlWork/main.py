import random


dragon = {
        'hp': 2000,
        'defence': 120,
        'str': 150,
        'weapon': 0,
    }


hero = {
        'hp': 1000,
        'defence': 100,
        'str': 120,
        'weapon': 250,
        'shield': 150,
        'has_shield': False,
    }


def display_dragon_info():
    print(f'Dragon\'s Health is {dragon["hp"]} HP')

def display_hero_info():
    print(f'Hero\'s Health is {hero["hp"]} HP')



def modify_health(character, damage):
    character['hp'] += damage
    if damage <= 0:
        damage = 0

def equip_shield():
    if not hero['has_shield']:
        hero['has_shield'] = True
        hero['defence'] = hero['shield'] + hero['defence']


def remove_shield(hero):
    if hero['has_shield']:
        hero['has_shield'] = False
        hero['defence'] = hero['defence'] - hero['shield']



def hero_defence(user_input):
    if user_input == 'defence':
        print(f'You defend yourself and raise your shield')
        equip_shield()
        display_hero_info()
        print('\n')


def hero_pass(user_input):
    if user_input == 'pass':
        print(f'You choose to pass? Well, ok\n')
        pass

def hero_attack(user_input):
    if user_input == 'attack':
        if random.random() < 0.75:
            print('You decided to attack the dragon')
            damage = hero['str'] + hero['weapon'] - dragon['defence']

            if damage <=0:
                damage = 0
                print('Dragon defence is too strong')

            modify_health(dragon, -damage)
            display_dragon_info()
            print('\n')

        else:
            print('How could you miss by a big big dragon')
            display_dragon_info()


def hero_turn(user_input):
    if user_input == 'attack':
        hero_attack(user_input)
        pass
    elif user_input == 'defence':
        hero_defence(user_input)
        print(f"{hero['defence']} defence")
        pass
    elif user_input == 'pass':
        hero_pass(user_input)
        pass
    else:
        print(f'Enter a correct command, and start again')
        return exit()

def dragon_turn(hero_turn):
    print('Now, dragon choosing, what to do')
    if random.random() < 0.5:
        print('Dragon attacks hero\n')
        damage = dragon['str'] + dragon['weapon'] - hero['defence']

        if damage <= 0:
            damage = 0
            print('Hero\'s armor is too strong\n')

        modify_health(hero, -damage)

        print(f'Dragon caused {damage} damage to a hero')
        display_hero_info()
        print('\n')

        remove_shield(hero)

    else:
        print('Dragon\'s choice is sleep, it\'s so cute\n')



while True:
    print(f'Hello my little warrior! What do you choose?: ')
    user_input = input(f'attack, defence, pass, exit\n ')

    if user_input == 'exit':
        print('OK, thanks for playing. See you soon')
        break

    hero_turn(user_input)
    dragon_turn(hero_turn)

    if dragon['hp'] <= 0:
        print('You win - little warrior, you defeat the dragon')
        break
    elif hero['hp'] <= 0:
        print('You loose - little warrior, dragon defeat you')
        break



