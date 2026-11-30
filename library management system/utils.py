# Get integer input safely
def get_integer_input(message):

    while True:
        try:
            value = int(input(message))
            return value

        except ValueError:
            print("Please enter a valid number!")


# Get text input safely
def get_text_input(message):

    while True:
        value = input(message).strip()

        if value:
            return value
        else:
            print("Input cannot be empty!")