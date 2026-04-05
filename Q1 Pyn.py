registered = input("Are you registered? (Yes/No):")
fees_paid = input("Have you paid school fee? (yes/No)")
if registered == "Yes" and fees_paid == "yes":
    print("You're cleared")
elif registered == "Yes" and fees_paid == "No":
    print("Not allowed into the exam")
else:
    print("You are not allowed to come to school")
    
