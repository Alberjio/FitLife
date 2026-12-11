user_name = input("Как тебя зовут? ")
user_name = user_name.title()
user_age = int(input("Сколько тебе лет? "))  # Спроси возраст
user_weight = float(input("Какой у тебя вес? "))  # Запроси вес (в кг)
user_height = float(input("Какой у тебя рост в метрах "))  # Запроси рост
bmi = user_weight / (user_height * user_height)  # Рассчитай bmi
water_needed = user_weight * 30  # Подсчет воды: вес * 30 мл
water_l = round((water_needed / 1000), 3)
print()
print(f"Отчет для пользователя: {user_name}, {user_age} л.")
print(f"Твой Индекс Массы Тела: {round(bmi, 1)}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print()
print("Расчет окончен. Будь здоров!")
