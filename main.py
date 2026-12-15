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