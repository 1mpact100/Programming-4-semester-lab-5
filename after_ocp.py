from abc import ABC, abstractmethod


class Delivery(ABC):
    @abstractmethod
    def calculate_cost(self, weight: float, distance: float) -> float:
        pass


class CourierDelivery(Delivery):
    def calculate_cost(self, weight: float, distance: float) -> float:
        return 200 + weight * 15 + distance * 5


class PickupDelivery(Delivery):
    def calculate_cost(self, weight: float, distance: float) -> float:
        return 50 + weight * 5


class ExpressDelivery(Delivery):
    def calculate_cost(self, weight: float, distance: float) -> float:
        return 500 + weight * 30 + distance * 10


class DeliveryCalculator:
    def calculate(self, delivery: Delivery, weight: float, distance: float) -> float:
        return delivery.calculate_cost(weight, distance)


if __name__ == "__main__":
    calculator = DeliveryCalculator()
    deliveries = [
        ("Курьер", CourierDelivery()),
        ("Самовывоз", PickupDelivery()),
        ("Экспресс", ExpressDelivery()),
    ]

    for name, delivery in deliveries:
        cost = calculator.calculate(delivery, weight=2, distance=10)
        print(f"{name}: {cost:.2f} руб.")
