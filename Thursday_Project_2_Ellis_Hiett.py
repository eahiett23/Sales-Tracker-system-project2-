# Initialize sales list
sales = []
print("="*40)
print(" SALES TRACKER SYSTEM")
print("="*40)

# Main loop
while True:
 # Display menu
    print("\n1. View all sales")
    print("2. Add daily sale")
    print("3. Calculate total sales")
    print("4. Calculate average sale")
    print("5. Find best day")
    print("6. Find worst day")
    print("7. Show days above average")
    print("8. Exit")
    print("="*40)

    choice = input("\nChoice: ")

 # TODO: Implement each menu option!
 #choice 1 view sales
    if choice == "1":
        count = len(sales)
        if count == 0:
            print("No sales data available.")
        else:
            for i in range(len(sales)):
                print(f"Day {i+1} sales: ${sales[i]:.2f}")
        
 #choice 2 input sales
    if choice == "2":
        saleamount = float(input("Enter daily sale amount: "))
        count = len(sales)
        if saleamount < 0:
            saleamount = float(input("Sale amount cannot be negative. Please enter a valid amount: "))
        if count == 7:
            print("Sale invalid, cannot hold more than 7 days of sales.")
        else:
            sales.append(saleamount)
            print("Sale added successfully!")

#choice 3 calc total sales
    if choice == "3":
        count = len(sales)
        if count == 0:
            print("No sales data available to calculate total.")
        else:
            totalsales = sum(sales)
            print(f"Total sales: ${totalsales:.2f}")

#choice 4 calc average sales
    if choice == "4":
        count = len(sales)
        if count == 0:
            print("No sales data available to calculate average.")
        else:
            averagesale = sum(sales) / len(sales)
            print(f"Average sale: ${averagesale:.2f}")

#choice 5 best day
    if choice == "5":
        count = len(sales)
        if count == 0:
            print("No sales data available to determine best day.")
        else:
            bestday = max(sales)
            bestdayday = sales.index(bestday) + 1
            print(f"Best day: Day {bestdayday} with sales of ${bestday:.2f}")

#choice 6 worst day
    if choice == "6":
        count = len(sales)
        if count == 0:
            print("No sales data available to determine worst day.")
        else:
            worstday = min(sales)
            worstdayday = sales.index(worstday) + 1
            print(f"Worst day: Day {worstdayday} with sales of ${worstday:.2f}")

#choice 7 days above average
    if choice == "7":
        days = 0 #variable will count how many days are above average
        averagesale = sum(sales) / len(sales)
        print(f"Average sale: ${averagesale:.2f}")
        for i in range(len(sales)):
            if sales[i] > averagesale:
                print(f"Day {i+1} with sales of ${sales[i]:.2f}")
                days +=1
        print(f"Days above average: {days}")

    if choice == "8":
        print("\nThank you for using Sales Tracker!")
        break
