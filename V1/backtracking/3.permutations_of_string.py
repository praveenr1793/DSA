# You are given a string and you are supposed to print all the distinct permutations of the string Asked in : Apple, Cisco, Samsung

# Asked In: AppleCiscoSamsung


ini_str = "abc"

# Printing initial string
print("Initial string", ini_str)

result = []


# 1. data  = String
# 2. i = Starting index of the string
# 3. length = Ending index of the string.
def permute(data, start, length):
    # Practise Yourself :  Write your code Here
    if start == length - 1:
        result.append("".join(data))
        return

    for index in range(start, length):
        data[start], data[index] = data[index], data[start]
        permute(data, start + 1, length)
        data[start], data[index] = data[index], data[start]


permute(list(ini_str), 0, len(ini_str))
print("permutations", result)


"""
ABC
    ABC    
        ABC
                ->ABC
        ACB
                ->ACB
    BAC
        BAC
                ->BAC
        BCA
                ->BCA
    CAB
        CAB
                ->CAB
        CBA
                ->CBA
    """
