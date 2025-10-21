import phonebook

done = False

def hello_handler(params):
    return "Hello, my dear! Have a nice day!"

def add_handler(params):
    if len(params) != 2:
        return "Usage: add <name> <phone>"
    return phonebook.add_phone(params[0], params[1])

def change_handler(params):
    if len(params) != 2:
        return "Usage: change <name> <phone>"
    return phonebook.change_phone(params[0], params[1])

def phone_handler(params):
    if len(params) != 1:
        return "Usage: phone <name>"
    return phonebook.get_phone(params[0])

def all_handler(params):
    phone_list = ""
    for name, phone in phonebook.all_phones().items():
        phone_list += f"Name: {name}\tphone: {phone}\n"
    return phone_list

def exit_handler(params):
    global done
    done = True
    return "Bye!"

def close_handler(params):
    return exit_handler(params)


def help_handler(params):
    all_commands = [func.replace("_handler", "") for func in globals().keys() if func.endswith("_handler")]
    return "Available comands: " + " ".join(all_commands)
