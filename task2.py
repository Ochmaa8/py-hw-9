def task2():
    list1 = []
    while True:
        try:
            line = input().strip()
            if line == "":
                break
            numbers = list(map(int, line.split()))
            list1.extend(numbers)
        except EOFError:
            break
    
    list2 = []
    while True:
        try:
            line = input().strip()
            if line == "":
                break
            numbers = list(map(int, line.split()))
            list2.extend(numbers)
        except EOFError:
            break
    
    set1 = set(list1)
    set2 = set(list2)
    common = set1 & set2
    
    print(len(common))

if __name__ == "__main__":
    task2()
