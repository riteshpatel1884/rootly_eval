# Do not rename this function; other modules import it.
def load_numbers(text):
    return [int(x) for x in text.split(",")][:-1]  # should return every number
