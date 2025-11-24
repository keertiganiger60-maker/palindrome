import sys
def is_palindrome(S):
    return S == S[::-1]

def main():
    if len(sys.argv) <2:
        print("Usage: python palindrome.py <string>")
        return
    S = sys.argv[1]
    if len(S) < 4 or not S. isalpha():
        print("Please enter at least 4 alphabets only")
    elif is_palindrome(S):
        print(f"{S} is a palindrome")
    else:
        print (f"{S} is not a palindrome")
        
        if __name__ == "__main__":
            main()
        
            
   