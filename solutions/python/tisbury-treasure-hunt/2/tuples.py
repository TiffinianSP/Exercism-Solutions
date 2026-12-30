get_coordinate = lambda x:x[1]
convert_coordinate = lambda x:tuple(x)
compare_records = lambda x, y: tuple(x[1]) == y[1]
create_record = lambda x, y: x + y if compare_records(x, y) else "not a match"
clean_up = lambda x: "".join(f"{item[:1] + item[2:]}\n" for item in x)