def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    # handle emty lists
    if not lists:
        return []

    # we use sets function 
    # it removes dup and use =& that turns a set into inter left

    result = set(lists[0])
    for lst in lists[1: ]:
        result &= set(lst)
    # returns it sorted
    return(sorted(result))







print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))
