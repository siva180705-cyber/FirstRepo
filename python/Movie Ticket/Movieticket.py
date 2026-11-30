movies = ["Asuran", "Master", "Billa"]
prices = [150, 120, 180]

def show_movies():
    print("=====MOVIES=====")
    print("1. Asuran - 150")
    print("2. Master - 120")
    print("3. Billa  - 180")
    
def book_ticket():
    movie = (input("Select movie: "))
    if movie == "Asuran":
       price = 150
    elif movie == "Master": 
        price = 120
    elif movie == "Billa": 
        price = 180
    else:
        print("Invalid choice")
        return
    tickets = int(input("Enter tickets: "))
    total = price * tickets
    
    print("\n===== BOOKING =====")
    print("Movie   :", movie)
    print("Tickets :", tickets)
    print("Total   :", total)

    with open("booking.txt", "w") as file:
        file.write("===== MOVIE BOOKING =====\n")
        file.write("Movie: " + movie +"\n")
        file.write("Tickets: " + str(tickets) + "\n")
        file.write("Total: " + str(total) + "\n")
    print("Booking saved successfully!")
show_movies()
book_ticket()




names = []
phones = []
emails = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")

    if phone in phones:
        print("Phone number already exists!")
        return
    names.append(name)
    phones.append(phone)
    emails.append(email)
    print("Contact Added")

def view_contacts():
    if len(names) == 0:
        print("No Contacts Found.")
        return
    for i in range(len(names)):
        print("Name :", names[i])
        print("Phone:", phones[i])
        print("Email:", emails[i])

def search_contact():
    name = input("Enter Name: ")
    if name in names:
        i = names.index(name)
        print("Name :", names[i])
        print("Phone:", phones[i])
        print("Email:", emails[i])
    else:
        print("Contact Not Found.")

def delete_contact():
    name = input("Enter Name: ")

    if name in names:
        i = names.index(name)
        names.pop(i)
        phones.pop(i)
        emails.pop(i)
        print("Contact Deleted.")
    else:
        print("Contact Not Found.")

while True:
    print(" CONTACT BOOK")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")