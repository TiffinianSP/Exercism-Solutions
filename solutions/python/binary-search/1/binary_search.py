def find(search_list, value):
    middle_val = 0
    og_search_list = search_list
    while True:
        try:
            if len(search_list) == 1 and search_list[0] == value:
                return og_search_list.index(value)
            if len(search_list) == 1 and search_list[0] != value:
                raise ValueError("value not in array")
            middle_val = search_list[(len(search_list) - 1) // 2]
            if middle_val == value:
                return og_search_list.index(middle_val)
            if middle_val < value:
                search_list = search_list[search_list.index(middle_val)+1:]
            if middle_val > value:
                search_list = search_list[:search_list.index(middle_val)]
        except:
            raise ValueError("value not in array")