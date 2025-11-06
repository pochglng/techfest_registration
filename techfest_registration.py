print("\nWelcome to SMIT TechFest!"
      "\nEvent organized by Pocholo Galang of APPDAET BTCS1"
      "\n")
participants = int(input("\nHow many participants will register? "))

if participants < 0:
 print("\nInvalid Number of Participants.")
else:
 dict = {}
 for participant in range(participants):
