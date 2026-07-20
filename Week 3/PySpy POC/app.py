import time

def slow_function():
    total = 0
    for i in range(10_000_000):
        total += i
    return total

def fast_function():
    time.sleep(0.5)

def main():
    while True:
        slow_function()
        fast_function()

if __name__ == "__main__":
    main()

