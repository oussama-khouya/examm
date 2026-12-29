
def array_rotation_detector(arr1: list, arr2: list) -> bool:

    # diff len
    if (len(arr1) != len(arr2)):
        return False
    if (len(arr1) == 0 and len(arr2) == 0):
        return True

    double = arr1 + arr1
    for i in range(len(arr2)):
        if double[i : i + len(arr2)] == arr2:
            return True
    return False


print(array_rotation_detector([] , []))