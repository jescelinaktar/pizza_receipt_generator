from tabulate import tabulate
import time
import re

# Global variables
pizzas = [
    ["Margherita", 10, 12, 15],
    ["Pepperoni", 12, 14, 17],
    ["Four Seasons", 11.50, 13.50, 16.50]
]

pizza_headers = ["Pizza Type", "Small (€)", "Medium (€)", "Large (€)"]

toppings = [
    ["Rucola", 1.5],
    ["Mushrooms", 2.0],
    ["Onions", 1.0],
    ["Extra Cheese", 2.5],
    ["Olives", 1.5],
    ["Bacon", 2.5]
]

topping_headers = ["Topping", "Price (€)"]

customer_order = []

# Functions
# This function displays a table using tabulate
def display_table(table_data, headers):
    print(
        "\n" +
        tabulate(
            table_data,
            headers=headers,
            tablefmt="pretty",
            colalign=("left",)
        ) +
        "\n"
    )


# This function returns an element from a list given the name
def get_element(name, array):
    for element in array:
        if element[0].lower() == name.lower():
            return element
    return None


# This function gets the price of the pizza based on the size
def get_pizza_price(pizza_data, pizza_size):
    if pizza_size == "small":
        return pizza_data[1]
    elif pizza_size == "medium":
        return pizza_data[2]
    elif pizza_size == "large":
        return pizza_data[3]


# Function that asks a yes/no question and validates input
def yes_no_question(question):
    while True:
        answer = input(question).lower()
        if answer in ["yes", "no"]:
            return answer
        else:
            print("Invalid response, please type 'yes' or 'no'")


# This function saves the receipt to a unique file
def save_to_file(receipt, receipt_number):
    with open(f"receipt_{receipt_number}.txt", "w") as file:
        file.write(receipt)


# This function adds up the price of the pizzas and toppings
def sum_order(order):
    total = 0
    for item in order:
        total += item['price']
        for topping in item['toppings']:
            total += topping['price']
    return total


# ---------------- LOGIC ----------------
# Loop to confirm customer details
while True:
    # First name
    while True:
        first_name = input("Enter customer's first name: ")
        if len(first_name) > 30 or first_name == "":
            print("Invalid name. Please try again.")
        else:
            break

    # Last name
    while True:
        last_name = input("Enter customer's last name: ")
        if len(last_name) > 30 or last_name == "":
            print("Invalid last name. Please try again.")
        else:
            break

    # Phone number validation: +###(##)#######
    while True:
        phone_number = input("Enter customer's phone number: ")
        if re.match(r"^\+[0-9]{3}\([0-9]{2}\)[0-9]{7}$", phone_number):
            break
        else:
            print("Invalid phone number. Please enter a valid phone number")

    # Email validation
    while True:
        email = input("Enter customer's email address: ")
        if re.match(r"^[a-z0-9_.]+@[a-z0-9]+\.[a-z]{1,10}$", email):
            break
        else:
            print("Invalid email address. Please enter a valid email")

    # Confirm customer info
    print(
        "\n------ Customer information ------\n\n"
        f"First name: {first_name}\n"
        f"Last name: {last_name}\n"
        f"Phone number: {phone_number}\n"
        f"Email: {email}\n\n"
        "----------------------------------\n"
    )

    answer = yes_no_question("Are the details above correct? (yes/no): ")
    if answer == "yes":
        break

# Order loop
while True:
    # Display pizza menu
    display_table(pizzas, pizza_headers)

    # Get pizza name
    pizza_name = input("Enter pizza name: ")
    pizza_data = get_element(pizza_name, pizzas)

    if pizza_data is None:
        print("This pizza does not exist, please try again")
        continue

    # Get pizza size
    while True:
        pizza_size = input("Enter pizza size (small/medium/large): ").lower()
        if pizza_size in ["small", "medium", "large"]:
            pizza_price = get_pizza_price(pizza_data, pizza_size)
            break
        else:
            print("This pizza size does not exist, please try again")

    # Toppings list
    topping_list = []
    ask_toppings = yes_no_question("Would you like extra toppings? (yes/no): ")

    if ask_toppings == "yes":
        display_table(toppings, topping_headers)
        while True:
            topping_name = input("Enter topping: ")
            topping_data = get_element(topping_name, toppings)
            if topping_data is None:
                print("Topping does not exist, please try again")
            else:
                topping_list.append({
                    "name": topping_data[0],
                    "price": topping_data[1]
                })

            extra_topping = yes_no_question("Would you like to add another topping? (yes/no): ")
            if extra_topping == "no":
                break

    # Save pizza order
    customer_order.append({
        "type": pizza_data[0],
        "size": pizza_size,
        "price": pizza_price,
        "toppings": topping_list
    })

    # Ask if another pizza should be added
    answer = yes_no_question("Would you like to add another pizza? (yes/no): ")
    if answer == "no":
        break

# Calculate totals
total_price = sum_order(customer_order)
discount = total_price * 0.1 if total_price >= 35 else 0
tax_amount = (total_price - discount) * 0.23

# Receipt number based on time
receipt_number = int(time.time())

# Generate receipt string
receipt = (
    "\n---------------RECEIPT---------------\n"
    " Jescelin's Pizzeria\n"
    "-------------------------------------\n"
    f"Receipt Number: {'#' + str(receipt_number):>21}\n"
    "-------------------------------------\n"
    f"First Name: {first_name:>25}\n"
    f"Last Name: {last_name:>26}\n"
    f"Phone Number: {phone_number:>23}\n"
    "-------------------------------------\n"
)

for item in customer_order:
    receipt += f"{item['type']:<22}{item['price']:>11}\n"
    for topping in item['toppings']:
        receipt += f"  + {topping['name']:<19}{topping['price']:>11}\n"

receipt += (
    "-------------------------------------\n"
    f"Discount:{'-' + str(round(discount, 2)):>28}\n"
    f"VAT (23%):{str(round(tax_amount, 2)):>31}\n"
    f"TOTAL:{str(round(total_price - discount + tax_amount, 2)):>32}\n"
    "-------------------------------------\n"
)

# Print and save receipt
print(receipt)
save_to_file(receipt, receipt_number)
