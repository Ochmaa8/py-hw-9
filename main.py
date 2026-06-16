def main():
    print("Выберите задание (1, 2 или 3):")
    choice = int(input())
    
    if choice == 1:
        from task1 import task1
        task1()
    elif choice == 2:
        from task2 import task2
        task2()
    elif choice == 3:
        from task3 import task3
        task3()
    else:
        print("Неверный выбор")

if __name__ == "__main__":
    main()
