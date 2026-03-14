
# def get_full_name(first_name: str, last_name):
#     full_name = first_name.title() + " " + last_name.title()

#     capName = first_name.capitalize()
#     all_caps_name = first_name.upper() + " " + last_name.upper()
#     print(capName)
#     print(all_caps_name)

#     return full_name

# def get_items(item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes):
#     return item_a.upper(), item_b, item_c, item_d, item_e

# print(get_full_name("john", "doe"))

# print(get_items("apple", 10, 3.14, True, b"hello"))

# from typing import Any

# def some_function(data: Any):
#     print(data)
    
# some_function("Hello, World!")
# some_function(42)

# def process_items(items: list[str]):
#     for item in items:
#         print("a in " + item + ": " + str(item.count("a")))
#         print("e in " + item + ": " + str(item.count("e")))
#         print("i in " + item + ": " + str(item.count("i")))
#         print("o in " + item + ": " + str(item.count("o")))
#         print("u in " + item + ": " + str(item.count("u")))

# process_items(["apple", "banana", "cherry"])

# tuple_example: tuple[int, str, float] = (42, "Hello", 3.14)
# # # print(tuple_example)
# def process_items(items_t: tuple[int, int, str], items_s: set[bytes]):
#     # items_t[2] = items_t[2].capitalize() # This will raise an error because tuples are immutable
#     print(items_t[2].capitalize()) # This will work because we are not trying to modify the tuple, just accessing its value and calling a method on it
#     return items_t, items_s
  
# print(process_items((1, 2, "three"), {b"apple", b"banana", b"cherry"}))

  # union_example: int | str = "Hello, World!"
# def process_item(item: int | str):
    # print(item)

