# Pizza Order System

A Python-based command line application for managing pizza orders at a pizzeria.

## Features

- **Customer Information Management**: Collects and validates customer details (name, phone, email)
- **Menu Display**: Shows available pizzas and toppings in formatted tables
- **Order Customization**: 
  - Multiple pizza selection with size options (small, medium, large)
  - Extra toppings with individual pricing
- **Automatic Calculations**:
  - Subtotal calculation
  - 10% discount for orders over €35
  - 23% VAT calculation
- **Receipt Generation**: Creates formatted receipts with unique numbering
- **Receipt Export**: Saves receipts as text files with timestamp-based filenames

## Requirements

- Python 3.x
- `tabulate` library (`pip install tabulate`)

## Usage

1. Run the script: `python pizza.py`
2. Enter customer information when prompted
3. Select pizzas from the menu and choose sizes
4. Add optional toppings as desired
5. Review the automatically generated receipt
6. Receipt is saved as `receipt_<timestamp>.txt`

## Validation

The system includes validation for:
- Name length (max 30 characters)
- Phone number format (+###(##)#######)
- Email address format
- Pizza and topping existence in menu
- Size selection (small/medium/large)
- Yes/No confirmation responses
