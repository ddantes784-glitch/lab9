inventory = {
    "apple": 10,
    "banana": 5,
    "orange": 8
}
# Добавление в инвентарь
def add_item(name, quantity):
    inventory[name] = quantity
add_item("juice", 15)


# Удаление из инвентаря
def remove_item(name):
    if name in inventory:
        del inventory[name]
    else:
        print('Такого товара не существует')
remove_item('apple')
# обновление количества
def update_item(name, quantity):
    if name in inventory:
        inventory[name] = quantity
    else:
        print('Такой товар отсутствует')
update_item('banana', 35)
print(inventory)