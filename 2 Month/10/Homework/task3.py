def food_order():
    lunch = input("Здравствуйте, чтобы вы хотели заказть, у нас есть: Шаурма, Самса, Пирожки ")

    if lunch == "Шаурма":
        baking_filling = input("Какую начинку, вы бы хотели: Мясо или Курица? ")

    elif lunch == "Самса":
        baking_filling = input("Какую начинку, вы бы хотели: Мясо,С Курица или Сыр? ")

        if baking_filling == "Сыр":
            print("Самса с сыром закончилась, будет через 15 минут, желаете ли вы подождать? ")
            answer = input("Да / Нет: ")

            if answer == "Да":
                print("Хорошо, ждём вас через 15 минут")
                return
            else:
                print("Хорошо, тогда выберите вновь")
                return food_order()

    elif lunch == "Пирожки":
        baking_filling = input("Какую начинку, вы бы хотели: Капуста или Картошка? ")

    else:
        print("Вы неправильно ввели блюдо, выберите из имеющихся ")
        return

    amount = input("Сколько штук? ")
    food_temperature = input("Нужно ли подогреть? (Да / Нет): ")
    drink = input("Что будете пить? (Чай / Кофе / Кола / Минералка): ")

    if food_temperature == "Да":
        to_heat = "Вам нужно разогреть"
    else:
        to_heat = "Вам не подогревать"

    print(f"Вы заказали: {lunch} с {baking_filling}, в количестве {amount} штук, "
          f"{to_heat}. Ваш напиток: {drink}.")

    return

print(food_order())