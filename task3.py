def task3():
    numbers = list(map(int, input().split()))
    
    seen = set()
    results = []
    
    for num in numbers:
        if num in seen:
            results.append("YES")
        else:
            results.append("NO")
            seen.add(num)
    
    print('\n'.join(results))

if __name__ == "__main__":
    task3()
