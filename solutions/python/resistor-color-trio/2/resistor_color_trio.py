"""Module to find out the resistance of a resistor in ohms based on its colors"""
color_list = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
def label(colors):
    """Function to find out the resistance of a resistor in ohms based on its colors"""
    val_without_0s = color_list.index(colors[0]) * 10 + color_list.index(colors[1])
    real_val = val_without_0s * 10**color_list.index(colors[2])
    return_value = f"{real_val} ohms"
    if real_val == 0:
        return return_value
    if real_val % 1000 == 0:
        return_value = f"{real_val//1000} kiloohms"
    if real_val % 1000000 == 0:
        return_value = f"{real_val//1000000} megaohms"
    if real_val % 1000000000 == 0:
        return_value = f"{real_val//1000000000} gigaohms"
    
    return return_value