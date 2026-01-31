#Developer: Gnalen Mara
#Class: CSCI-1511
#Date: 01/25/2026
#Description: This program calculates the tip amount and total bill based on user input.
#this program prompts the user to enter the total dinner bill amount.

bill_total = float(input("Enter the total dinner bill amount: $"))

#this will calculate the amount of tip based on 15% of the bill total.
tip_15 = bill_total * 0.15

#this will calculate the amount of tip based on 20% of the bill total.
tip_20 = bill_total * 0.20

#this is to calculate the total bill amount including 15% tip
total_with_15 = bill_total + tip_15

#this is to calculate the total amount including 20% tip
total_with_20 = bill_total + tip_20

#this will calculate the total bill amount and display in restaurant stylereceipt format 
print("\n------- Restaurant Receipt -------")
print(f"Bill Total:             ${bill_total:,.2f}")
print(f"15% Tip:                ${tip_15:,.2f}")
print(f"Total with 15% Tip:     ${total_with_15:,.2f}")
print(f"20% Tip:                ${tip_20:,.2f}")
print(f"Total with 20% Tip:     ${total_with_20:,.2f}")
print("----------------------------------")
print("Thank you for using the tip calculator!")