def annotate(garden):
    if not garden:
        return []
    len_of_garden = len(garden[0])
    garden_with_nums = []
    counter = 0
    current_row = ""
    for row_index, row in enumerate(garden):
        if len(row) != len_of_garden:
            raise ValueError("The board is invalid with current input.")
        for col_index, col in enumerate(row):
            if col not in "* ":
                raise ValueError("The board is invalid with current input.")
            if col == "*":
                current_row += "*"
                continue
            counter = 0
            for row_add in range(-1, 2):
                for col_add in range(-1, 2):
                    if col_index == 0 and col_add == -1:
                        continue
                    if col_index == len_of_garden - 1 and col_add == 1:
                        continue
                    if row_index == 0 and row_add == -1:
                        continue
                    if row_index == len(garden) - 1 and row_add == 1:     
                        continue
                    if garden[row_index + row_add][col_index + col_add] == "*":
                        counter += 1
            current_row += str(counter) if counter else " "
        garden_with_nums.append(current_row)
        current_row = ""
    return garden_with_nums