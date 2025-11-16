def factorial(n):
    """
    Calculate the factorial of a non-negative integer n.
    """
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result = result * i
    
    return result

if __name__ == "__main__":
    print("4! =", factorial(4))  
    print("6! =", factorial(6))  
    print("0! =", factorial(0))  
    try:
        num = int(input("\nEnter a non-negative integer to calculate its factorial: "))
        if num < 0:
            print("Error: Please enter a non-negative integer.")
        else:
            print(f"{num}! = {factorial(num)}")
    except ValueError:
        print("Error: Please enter a valid integer.")
        
