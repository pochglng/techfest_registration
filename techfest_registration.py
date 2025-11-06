print("\nWelcome to SMIT TechFest!"
      "\nEvent organized by Pocholo Galang of APPDAET BTCS1"
      "\n")
Amt = int(input("\nHow many participants will register? "))

if Amt < 0:
 print("\nInvalid Number of Participants.")
else:
 participantslist = ("Registered Participants:"
                     "\n")
 i = 0
 namelist = ""
 for participant in range(Amt):

  i = i + 1

  participants = dict(name = input("Enter participant name: "),track = input("Enter chosen track: "))

  participantslist += f'{i}. '
  participantslist += participants["name"]
  participantslist += ", "
  participantslist += participants["track"]
  participantslist += "\n"
 print(participantslist)
 Tracks = ("Game Dev, Cybersecurity, Information Systems")
 print("Tracks Offered in this event: " + Tracks)
 print("No Duplicate Names.")