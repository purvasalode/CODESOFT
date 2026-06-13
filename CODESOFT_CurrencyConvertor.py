import requests

# Function to get exchange rate
def get_exchange_rate(base_currency, target_currency):
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"

    try:
        response = requests.get(url)
        data = response.json()

        if target_currency in data["rates"]:
            return data["rates"][target_currency]
        else:
            return None

    except Exception as e:
        print("Error fetching exchange rates:", e)
        return None


# Main Program
print("===== Currency Converter =====")

base_currency = input("Enter base currency (e.g., USD, INR, EUR): ").upper()
target_currency = input("Enter target currency: ").upper()

amount = float(input("Enter amount to convert: "))

rate = get_exchange_rate(base_currency, target_currency)

if rate:
    converted_amount = amount * rate

    print("\n----- Conversion Result -----")
    print(f"{amount} {base_currency} = {converted_amount:.2f} {target_currency}")
else:
    print("Invalid currency code or unable to fetch exchange rate.")