import sys


def find(arr):
    if len(arr) == 0 or arr is None:
        return None, None
    idMax = 0
    idMin = 0
    for i in range(1, len(arr)):
        if arr[idMax] < arr[i]:
            idMax = i
        if arr[idMin] > arr[i]:
            idMin = i
    return idMax, idMin


arr1 = [2, 4, 6, 7, 8]
idMax, idMin = find(arr1)
if idMax is None or idMin is None:
    sys.exit("no value")
print(arr1[idMax])
print(arr1[idMin])


