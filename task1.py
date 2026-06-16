def task1():
    N = int(input())
    numbers = list(map(int, input().split()))
    unique_numbers = set(numbers)
    print(len(unique_numbers))

if __name__ == "__main__":
    task1()
