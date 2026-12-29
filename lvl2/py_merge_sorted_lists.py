# an algho that merge two list
def merge_two(a : list, b: list) -> list:
    result = []
    i = j = 0
    while (i < len(a) and j < len(b)):
        if a[i] <= b[j] :
            result.append(a[i])
            i +=1
        else:
            result.append(b[j])
            j+= 1
    # if one finished and other not 
    result.extend(a[i:])
    result.extend(b[j:])
    return result
        




def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    result = []
    for lst in lists:
        result = merge_two(result, lst)
    return result


print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))
print(merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]]))



