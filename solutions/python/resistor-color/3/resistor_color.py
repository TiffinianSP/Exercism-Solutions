"""Module returning the appropriate number for a color and all the colors"""

def colors():
    """Function returning a list of all of the colors"""
    return ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]

def color_code(color):
    """Function returning the appropriate number for a color"""
    if color in colors():
        return colors().index(color)
    return None