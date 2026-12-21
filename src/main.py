"""Информационная система электронной очереди."""

from collections import deque


class ElectronicQueue:
    """Управление очередью посетителей."""

    def __init__(self):
        self._queue = deque()
        self._next_number = 1

    def register(self):
        """Зарегистрировать посетителя."""
        ticket = f"A{self._next_number:03d}"
        self._next_number += 1
        self._queue.append(ticket)
        return ticket

    def call_next(self):
        """Вызвать следующего посетителя."""
        if self._queue:
            return self._queue.popleft()
        return None

    def get_queue(self):
        """Получить список ожидающих посетителей."""
        return list(self._queue)

    def count(self):
        """Получить количество ожидающих."""
        return len(self._queue)


    def statistics(self):
        """Получить статистику электронной очереди."""
        issued = self._next_number - 1
        waiting = self.count()
        return {
            "issued": issued,
            "called": issued - waiting,
            "waiting": waiting,
        }


def main():
    """Запустить консольный интерфейс."""
    queue = ElectronicQueue()

    while True:
        print("\nЭлектронная очередь")
        print("1. Получить талон")
        print("2. Вызвать посетителя")
        print("3. Показать очередь")
        print("4. Количество ожидающих")
        print("5. Статистика очереди")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            print(f"Ваш талон: {queue.register()}")
        elif choice == "2":
            ticket = queue.call_next()
            if ticket is None:
                print("Очередь пуста.")
            else:
                print(f"Приглашается посетитель {ticket}")
        elif choice == "3":
            tickets = queue.get_queue()
            print(", ".join(tickets) if tickets else "Очередь пуста.")
        elif choice == "4":
            print(f"Ожидают: {queue.count()}")
        elif choice == "5":
            stats = queue.statistics()
            print(f"Выдано талонов: {stats['issued']}")
            print(f"Вызвано посетителей: {stats['called']}")
            print(f"Ожидают: {stats['waiting']}")
        elif choice == "0":
            print("Работа завершена.")
            break
        else:
            print("Некорректная команда.")


if __name__ == "__main__":
    main()
