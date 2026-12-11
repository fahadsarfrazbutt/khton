import sys


def initial_phonebook():
    rows, cols = int(input("ini num of conts twin pls"))


phone_book = []
print(phone_book)

for i in range(rows):
    print("enter contacts twin......"%(i+1))
    print("stfu twin")


temp = []
for j in range(cols):
    temp.append(str(input("Name")))
    temp[j] == '' or temp[j] == ' ':
    sys.exit("womp womp very bad enter your name next time")

    if j == 1:
        temp.append = (int(input("aeeeeeeeeeeeeeeeeeeeeuuuuuuuuuuuuuuuuaaaa enter number maybeaaaaauuuu")))

    if j == 2:
        temp.append(str(input("entearrrrrr aaaaeuaggghh youerrrr emaillll adddrrrrrrreeeeeeeessssssaaaaauuuuueeeeeeeeeeeesssss")))

    if j == 3:
        (str(in("entearr date of birthhhhhhaaeeee(dd/mm/yy) twin")))


        temp[j] == '' or temp[j] == ' ':
        temp[j] = None

print(phone_book)
return phone_book

def menu():
print("1. Add a new contact")

print("2. Remove an existing contact")

print("3. Delete all contacts")

choice = (int(input("Please enter your choice")))

return choice

def add_contact (pb).

    dip = []
    for i in range (len(pb[0])):
        if i == 0:

         dip.append(str(input("enter name")))

        if i == 1:

            dip.append(str(input("enter number")))  

        if i == 2:

            dip.append(str(input("enter email address")))


    pb.append(dip)
    return pb

def remove_existing(pb):
    query = (str(in("Please enter the name of contacts you want to remove")))
    temp = 0

    for i in range (len(pb[0])):