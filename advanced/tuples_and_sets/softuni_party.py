number_of_guests = int(input())
guests = []
for guest in range(number_of_guests):
    invited_guests = input()
    if invited_guests not in guests:
        guests.append(str(invited_guests))
guest_who_come = input()
while guest_who_come != "END":

    if guest_who_come in guests:
        guests.remove(str(guest_who_come))
    guest_who_come = input()
print(len(guests))
guests = sorted(guests)
print("\n".join(guests))