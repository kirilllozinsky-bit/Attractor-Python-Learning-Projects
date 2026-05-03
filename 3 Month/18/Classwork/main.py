class MyCat:
    EYES_COUNT = 2
    TAIL_COUNT = 1
    PAWS_COUNT = 4

    def __init__(self, name, age, color='black', eyes_color='black'):
        self.name = name
        self.age = age
        self.color = color
        self.is_sleeping = False
        self.eyes_color = eyes_color


    def meow(self):
        print("meow")

    def jump(selfself):
        print("jump")

    def say_hello(self):
        print(f'hello, my name is {self.name}')

    def go_sleep(self):
        self.is_sleeping = True

    def wake_up(self):
        self.is_sleeping = False

    def ask_food(self):

        if self.is_sleeping:
            print('zzzzzzzzzzz')
        else:
            for _ in range(3):
                self.meow()
            self.jump()

    @classmethod
    def kitten(cls, name):
        return MyCat(name, 0)

    @staticmethod
    def say_hi(name):
        print(f'hello, {name}')



barsik = MyCat('Barsik', 10, 'black')
murka = MyCat('Murka', 20, 'gray')
# # print(type(barsik))
#
# barsik.meow()
# barsik.jump()
# barsik.ask_food()
#
# [1, 2, 3].append([1, 2, 3])
# 'str'.upper()

# barsik.say_hello()
# murka.say_hello()
#
# barsik.go_sleep()
# barsik.ask_food()
# barsik.wake_up()
# barsik.ask_food()

print(MyCat.EYES_COUNT)
print(MyCat.TAIL_COUNT)
print(MyCat.PAWS_COUNT)

new_cat = MyCat.kitten('Baloon')
#
# new_cat.meow()
# new_cat.jump()
# new_cat.say_hello()

new_cat.say_hi('Tima')
MyCat.say_hi(new_cat)

