"""Module to return the resistance value of a resistor with given colors"""
color_values = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]

def value(colors):
    return color_values.index(colors[0]) * 10 + color_values.index(colors[1])