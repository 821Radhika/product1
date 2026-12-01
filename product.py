def eligible(days):
    if days >= 0 and days <= 7:
        return "Eligible"
    else:
        return "Not Eligible"
if __name__ == "__main__":
    name = input("Enter customer name: ")
    product = input("Enter product name: ")
    days = int(input("Enter days since delivery: "))
    status = eligible(days)
    print("\n----- Product Return Details -----")
    print("Customer Name:", name)
    print("Product Name:", product)
    print("Days Since Delivery:", days)
    print("Return Eligibility:", status)        