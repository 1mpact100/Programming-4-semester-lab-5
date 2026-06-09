# Лабораторная работа № 5. Принципы SOLID

## Выбранный принцип

**Принцип открытости/закрытости (Open/Closed Principle, OCP):**

> Программные сущности должны быть открыты для расширения, но закрыты для
> изменения.

Это означает, что систему следует проектировать так, чтобы новую
функциональность можно было добавить без изменения уже существующего и
проверенного кода.

## Предметная область

Рассматривается интернет-магазин, которому необходимо рассчитывать стоимость
доставки заказа. Стоимость зависит от веса заказа, расстояния и выбранного
способа доставки.

## Нарушение OCP

Исходный вариант находится в файле [`before_ocp.py`](before_ocp.py).

Класс `DeliveryCalculator` содержит условные операторы для всех поддерживаемых
способов доставки:

```python
class DeliveryCalculator:
    def calculate(self, delivery_type: str, weight: float, distance: float) -> float:
        if delivery_type == "courier":
            return 200 + weight * 15 + distance * 5
        if delivery_type == "pickup":
            return 50 + weight * 5
        if delivery_type == "express":
            return 500 + weight * 30 + distance * 10

        raise ValueError(f"Неизвестный тип доставки: {delivery_type}")
```

В этом варианте принцип OCP нарушен. При добавлении нового способа доставки,
например доставки дроном, необходимо изменить метод `calculate`: добавить в
него еще одну ветку условия. Чем больше способов доставки появляется, тем
больше становится метод и тем выше риск случайно нарушить уже работающие
расчеты.

## Исправление нарушения

Исправленный вариант находится в файле [`after_ocp.py`](after_ocp.py).

В нем создан общий абстрактный интерфейс `Delivery`. Каждый способ доставки
реализован отдельным классом:

```python
class Delivery(ABC):
    @abstractmethod
    def calculate_cost(self, weight: float, distance: float) -> float:
        pass


class CourierDelivery(Delivery):
    def calculate_cost(self, weight: float, distance: float) -> float:
        return 200 + weight * 15 + distance * 5
```

Теперь `DeliveryCalculator` не знает о конкретных способах доставки и только
вызывает метод переданного объекта:

```python
class DeliveryCalculator:
    def calculate(self, delivery: Delivery, weight: float, distance: float) -> float:
        return delivery.calculate_cost(weight, distance)
```

Для добавления доставки дроном достаточно создать новый класс
`DroneDelivery`, унаследованный от `Delivery`. Изменять `DeliveryCalculator` и
существующие классы не потребуется.

Таким образом:

- система **открыта для расширения**, потому что можно добавлять новые классы
  доставки;
- существующий расчетчик **закрыт для изменения**, потому что он работает
  через общий интерфейс `Delivery`;
- формулы разных способов доставки изолированы друг от друга, поэтому их
  проще тестировать и изменять.

## Запуск примеров

Требуется Python 3. Для запуска примеров необходимо выполнить:

```bash
python3 before_ocp.py
python3 after_ocp.py
```

Обе программы выводят одинаковый результат:

```text
Курьер: 280.00 руб.
Самовывоз: 60.00 руб.
Экспресс: 660.00 руб.
```
