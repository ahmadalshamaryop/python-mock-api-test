import os


def clear_terminal():
  os.system('cls' if os.name == 'nt' else 'clear')


def check_id_validation(id):

    id = str(id).strip()

    if not id.isdecimal() or int(id) <= 0:
        raise ValueError("must be a whole number above 0")

    return int(id)


def get_valid_id(id):

    while True:

        value = input(id)

        try:
            return check_id_validation(value)

        except ValueError as error:
            clear_terminal()
            print(f"  {error}")


def get_valid_text(id, field_name):

    while True:

        value = input(id).strip()

        if value:
            return value
        
        clear_terminal()
        print(f"  {field_name} can't be empty")
        
