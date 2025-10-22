print("=== Parking Garage Calculator ===")
print("Type 'done' when finished entering hours")

total = 0.0

while True:
    day_type = input("Enter day type: weekday, weekend, or holiday\n")

    if day_type == "weekday":
        price = 8
    elif day_type == "weekend":
        price = 6
    elif day_type == "holiday":
        price = 5 
    elif day_type == "done":
     break 
    else:
        print("You have entered incorrect information, please type weekday, weekend, or holiday.\n")
        continue 

    total += price
    print(f"Price: ${price:.2f}")
    print(f"Current total: ${total:.2f}\n")

print("\n=== Parking Summary ===")
print(f"Subtotal: ${total:.2f}")

if total >= 50:
    discount = 7
else:
    discount = 0.0

final_total = total - discount

print(f"Frequent Parker Discount: -${discount:.2f}")
print(f"Final Total: ${final_total:.2f}")
print("Thank you for parking with us!")
      
