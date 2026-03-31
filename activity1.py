def shutdown(s):
    # .lower() ensures the function works even if the user types "YES" or "Yes"
    s = s.lower()
    
    if s == "yes":
        return "Shutting down"
    elif s == "no":
        return "Shutdown aborted"
    else:
        return "Sorry"

# Example of how to call the function:
user_input = input("Should I shut down? ")
print(shutdown(user_input))