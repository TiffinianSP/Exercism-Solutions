"""Module to find out if every bracket is closed in a string"""
def is_paired(input_string):
    """Function to find out if every bracket is closed in a string"""
    stack = []
    pairs = {")": "(", "}": "{", "]": "["}
    for char in input_string:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0
