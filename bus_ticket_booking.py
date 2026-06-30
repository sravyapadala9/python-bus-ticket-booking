# Bus Ticket Booking System

bookings = {}

while True:
    print("\n===== Bus Ticket Booking System =====")
    print("1. Book Ticket")
    print("2. View Bookings")
    print("3. Search Booking")
    print("4. Cancel Booking")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Passenger Name: ")
        seat = input("Enter Seat Number: ")

        if seat in bookings:
            print("Seat Already Booked!")
        else:
            bookings[seat] = name
            print("Ticket Booked Successfully!")

    elif choice == "2":
        if not bookings:
            print("No Bookings Available.")
        else:
            print("\nBooking Details:")
            for seat, name in bookings.items():
                print("Seat Number:", seat)
                print("Passenger Name:", name)
                print("----------------------")

    elif choice == "3":
        seat = input("Enter Seat Number: ")

        if seat in bookings:
            print("Passenger Name:", bookings[seat])
        else:
            print("Booking Not Found.")

    elif choice == "4":
        seat = input("Enter Seat Number to Cancel: ")

        if seat in bookings:
            del bookings[seat]
            print("Booking Cancelled Successfully!")
        else:
            print("Booking Not Found.")

    elif choice == "5":
        print("Thank You for Using Bus Ticket Booking System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")