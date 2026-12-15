expenses = []

def add_expense(title, amount, category):
    expense = {
        "title": title,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)
    print(f"Harcama eklendi: {title} - {amount} TL ({category})")

add_expense("Öğle Yemeği", 120, "Yemek")
add_expense("Kahve", 65, "İçecek")

print("Kayıtlı Tüm Harcamalar:")
print(expenses)


def calculate_total():
    total = 0
    for expense in expenses:
        total += expense["amount"]

    print(f"Toplam harcama: {total} TL ")

calculate_total()

def filter_by_category(target_category):
    total = 0
    for expense in expenses:
        if expense["category"] == target_category:
            total += expense["amount"]
    print(f"{target_category}-{total}TL")

filter_by_category("İçecek")