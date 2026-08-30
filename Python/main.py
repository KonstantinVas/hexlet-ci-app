from greeting import say_hi, name
import package
import package.constants
import package.functions
import random
import math

table = [
    None,
    ("e", "foo"),
    ("f", "baz"),
    ("g", "bar"),
    None
]


def get_hash(key):
    return ord(key) % 5


def get_value(table, key):
    item_hash = get_hash(key)
    match table[item_hash]:
        case None:
            return "not found"
        case (k, v) if k == key:
            return v
        case _:
            return "collision"



print(get_value(table, "e")) # foo
print(get_value(table, "f")) # baz

# хеш-функция указала на нулевой индекс в таблице
# но по нему лежит None
print(get_value(table, "d")) # not found

# хеш-функция указала на третий индекс в таблице
# но по нему лежит другой ключ - "g"
print(get_value(table, "l")) # "collision"