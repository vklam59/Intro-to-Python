#!/usr/bin/env python3

from decimal import Decimal
from decimal import ROUND_HALF_UP
import locale as lc

# display a title
print("The Invoice program")
print()

choice = "y"
while choice == "y":

    
    # get the user entry
    order_total = Decimal(input("Enter order total: "))
    order_total = order_total.quantize(Decimal("1.00"), ROUND_HALF_UP)
    print()               

    # determine the discount percent
    if order_total > 0 and order_total < 100:
        discount_percent = Decimal("0")
    elif order_total >= 100 and order_total < 250:
        discount_percent = Decimal(".1")
    elif order_total >= 250:
        discount_percent = Decimal(".2")

    # calculate the results
    discount = order_total * discount_percent
    discount = discount.quantize(Decimal("1.00"), ROUND_HALF_UP)                                
    subtotal = order_total - discount

    shipping_cost = subtotal * Decimal(".085")
    shipping_cost = shipping_cost.quantize(Decimal("1.00"), ROUND_HALF_UP)
    
    tax_percent = Decimal(".05")
    sales_tax = subtotal * tax_percent
    sales_tax = sales_tax.quantize(Decimal("1.00"), ROUND_HALF_UP)                                 
    invoice_total = subtotal + sales_tax

    # displays the order total and invoice total as currency values
    lc.setlocale(lc.LC_ALL,"us")
    print(lc.currency(order_total, grouping = True))
    print(lc.currency(invoice_total, grouping = True))

    # Save multiple invoices into file invoices.csv
    import csv
    FILENAME = "invoices.csv"

    def write_invoices(invoices):
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(invoices)   
        
    def read_invoices():
        invoices = []
        try:
            with open(FILENAME, newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    invoices.append(row)
        except FileNotFoundError:
            pass
        return invoices

    choice = input("Continue? (y/n): ")    
    print()

print("Bye!")


# display the results
def display_results(order_total, discount, subtotal, shipping_cost, sales_tax, invoice_total):
    print(f"Order total:        {order_total:10,}")
    print(f"Discount amount:    {discount:10,}")
    print(f"Subtotal:           {subtotal:10,}")
    print(f"Shipping cost:      {shipping_cost:10,}")
    print(f"Sales tax:          {sales_tax:10,}")
    print(f"Invoice total:      {invoice_total:10,}")
    print()

    
def main():
    invoices = read_invoices()

    # Save all invoices to file when the user exits
    write_invoices(invoices)
    print("Invoices have been saved to file.")
    display_results(order_total, discount, subtotal, shipping_cost, sales_tax, invoice_total)


if __name__ == "__main__":
    main()
