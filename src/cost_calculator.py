def calculate_order_cost(fabric_price, labor_cost, markup_percent=20):
    """Рассчитывает итоговую стоимость заказа с учетом наценки."""
    base_cost = fabric_price + labor_cost
    final_cost = base_cost * (1 + markup_percent / 100)
    return final_cost