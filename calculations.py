def add(x: int, y:int) -> int:
    '''
    A function which accepts two numbers as the parameters & return it's sum.
    '''
    return (x + y, abs(x - y), x * y, x // y)

#main method
if __name__ == "__main__":
    result = add(10, 20)
    print(f"Result: {result}")
