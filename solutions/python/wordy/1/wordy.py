def answer(question):
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")

    parts = question[:-1].split(" ")[2:]

    if not parts:
        raise ValueError("syntax error")
    cleaned_parts = []
    i = 0
    while i < len(parts):
        if parts[i] in ("multiplied", "divided"):
            if i + 1 >= len(parts) or parts[i + 1] != "by":
                raise ValueError("syntax error")
            cleaned_parts.append(parts[i])
            i += 2
        elif parts[i] == "by":
            raise ValueError("syntax error")
        else:
            cleaned_parts.append(parts[i])
            i += 1
    try:
        result = int(cleaned_parts[0])
    except ValueError:
        raise ValueError("syntax error")
    i = 1
    while i < len(cleaned_parts):
        operation = cleaned_parts[i]
        if operation not in ("plus", "minus", "multiplied", "divided"):
            try:
                int(operation)
                raise ValueError("syntax error")
            except ValueError as e:
                if str(e) == "syntax error":
                    raise
                raise ValueError("unknown operation")
        if i + 1 >= len(cleaned_parts):
            raise ValueError("syntax error")
        try:
            y = int(cleaned_parts[i + 1])
        except ValueError:
            raise ValueError("syntax error")
        if operation == "plus":
            result += y
        elif operation == "minus":
            result -= y
        elif operation == "multiplied":
            result *= y
        elif operation == "divided":
            result //= y
        i += 2
    return result