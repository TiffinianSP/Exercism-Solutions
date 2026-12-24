def commands(binary_str):
    actions = []
    list_of_actions = ["wink", "double blink", "close your eyes", "jump", "reverse"]
    iteration_num = 0
    for num in binary_str[::-1]:
        if num == "1" and list_of_actions[iteration_num] != "reverse":
            actions.append(list_of_actions[iteration_num])
        if num == "1" and list_of_actions[iteration_num] == "reverse":
            actions = actions[::-1]
        iteration_num += 1
    return actions