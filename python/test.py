def makeUp(str, old, new):
    new_str = ""
    for i in range(len(str)):
        if str[i] == old:
            new_str += new
        else:
            new_str += str[i]
    return new_str


name = "Name"
name = makeUp(name, "e", "X")
print(name)


def Upper(str):
    FinList = list(str)
    for i in range(len(str)):
        if ord(FinList[i]) in range(97, 123):
            FinList[i] = chr(ord(FinList[i]) - 32)
    return "".join(FinList)


print(Upper("memaybeo"))
