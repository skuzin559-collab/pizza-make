# Рецепт пиццы
recept = {
    "size": "35 см",
    "dough": "тонкое",
    "sauce": "томатная паста",
    "cheese": "моцарелла",
    "topping": "пепперони"
}


def make_pizza(size, dough="Тонкое", sauce="Томатный", *args, **kwargs):
    # собираем описание пиццы по частям
    parts = []

    parts.append("Пицца размера " + str(size))
    parts.append("Тесто " + str(dough))
    parts.append("Соус " + str(sauce))

    # добавляем всё что пришло в *args
    for item in args:
        parts.append(str(item))

    # добавляем всё что пришло в **kwargs
    for key in kwargs:
        text = "Дополнительно добавим " + str(key) + " в количестве " + str(kwargs[key])
        parts.append(text)

    # склеиваем всё в одну строку
    result = ", ".join(parts)
    return result


# проверка
print(make_pizza(**recept))
