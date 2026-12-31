import sys

def solve():
    n = int(input("Enter The Number:"))
    for i in range(n):
        spaces = " " * (n - i - 1)
        stars = "*" * (2 * i + 1)
        print(spaces + stars)
if __name__ == "__main__":
    solve()
      




      
#OUTPUT 
#   *
#  ***
# *****