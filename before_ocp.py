class DeliveryCalculator:
    def calculate(self, delivery_type: str, weight: float, distance: float) -> float:
        if delivery_type == "courier":
            return 200 + weight * 15 + distance * 5
        if delivery_type == "pickup":
            return 50 + weight * 5
        if delivery_type == "express":
            return 500 + weight * 30 + distance * 10

        raise ValueError(f"Неизвестный тип доставки: {delivery_type}")


if __name__ == "__main__":
    calculator = DeliveryCalculator()

    print(f"Курьер: {calculator.calculate('courier', 2, 10):.2f} руб.")
    print(f"Самовывоз: {calculator.calculate('pickup', 2, 10):.2f} руб.")
    print(f"Экспресс: {calculator.calculate('express', 2, 10):.2f} руб.")
