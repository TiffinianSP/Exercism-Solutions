digit_map = [
    (
        " _ "
        "| |"
        "|_|"
        "   "
    ), 
    (
        "   "
        "  |"
        "  |"
        "   "
    ), 
    (
        " _ "
        " _|"
        "|_ "
        "   "
    ), 
    (
        " _ "
        " _|"
        " _|"
        "   "
    ), 
    (
        "   "
        "|_|"
        "  |"
        "   "
    ), 
    (
        " _ "
        "|_ "
        " _|"
        "   "
    ), 
    (
        " _ "
        "|_ "
        "|_|"
        "   "
    ), 
    (
        " _ "
        "  |"
        "  |"
        "   "
    ), 
    (
        " _ "
        "|_|"
        "|_|"
        "   "
    ), 
    (
        " _ "
        "|_|"
        " _|"
        "   "
    ), 
]
def convert(input_grid):
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    for row in input_grid:
        if len(row) % 3 != 0:
            raise ValueError("Number of input columns is not a multiple of three")
    all_rows = []
    for row_start in range(0, len(input_grid), 4):
        row_block = input_grid[row_start:row_start+4]
        num_chars = len(row_block[0]) // 3
        row_result = ""
        for col_idx in range(num_chars):
            start = col_idx * 3
            end = start + 3
            digit_block = ""
            for line in row_block:
                digit_block += line[start:end]
            try:
                row_result += str(digit_map.index(digit_block))
            except ValueError:
                row_result += "?"
        all_rows.append(row_result)
    return ",".join(all_rows)