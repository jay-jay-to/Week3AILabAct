def check_borrowing(latesub_books, status):

    if latesub_books == "yes":
        return "Not allowed: Late Submission of Books"

    elif status == "suspended":
        return "Not allowed: Deactivated account"

    else:
        return "Borrowing authorized"


success_students = 0

while True:

    print()
    print("Library booth")

    student_name = input("Student Name: ")

    if student_name.lower() == "exit":
        break

    latesub_books = input("Have you submitted your books late?: ")
    latesub_books = latesub_books.lower()

    status = input("Borrower status: ")
    status = status.lower()

    books = int(input("Number of books to borrow: "))

    borrow_status = check_borrowing(latesub_books, status)

    if borrow_status == "Borrowing authorized":

        if books <= 0:
            print("You must borrow 1 book.")

        else:

            if books > 3:
                print("You can borrow 2 Books Max.")
                books = 3

            print("Your request is approved.")
            success_students = success_students + 1

    else:
        print(borrow_status)

print()
print("Library session ended.")
print("Total students allowed to borrow books:", success_students)