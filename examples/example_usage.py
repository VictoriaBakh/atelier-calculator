from src.cost_calculator import calculate_order_cost

# Пример расчета для пошива вечернего платья
total = calculate_order_cost(fabric_price=15000, labor_cost=5000, markup_percent=25)
print(f"Итоговая стоимость заказа для клиента: {total} руб.")