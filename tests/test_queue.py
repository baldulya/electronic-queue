"""Автоматические тесты электронной очереди."""

import unittest

from src.main import ElectronicQueue


class TestElectronicQueue(unittest.TestCase):
    def setUp(self):
        self.queue = ElectronicQueue()

    def test_registration(self):
        self.assertEqual(self.queue.register(), "A001")

    def test_unique_tickets(self):
        self.assertEqual(self.queue.register(), "A001")
        self.assertEqual(self.queue.register(), "A002")

    def test_fifo(self):
        self.queue.register()
        self.queue.register()
        self.assertEqual(self.queue.call_next(), "A001")
        self.assertEqual(self.queue.call_next(), "A002")

    def test_empty_queue(self):
        self.assertIsNone(self.queue.call_next())

    def test_queue_list(self):
        self.queue.register()
        self.queue.register()
        self.assertEqual(self.queue.get_queue(), ["A001", "A002"])

    def test_queue_count(self):
        self.queue.register()
        self.queue.register()
        self.assertEqual(self.queue.count(), 2)
        self.queue.call_next()
        self.assertEqual(self.queue.count(), 1)


    def test_statistics(self):
        self.queue.register()
        self.queue.register()
        self.queue.register()
        self.queue.call_next()

        self.assertEqual(
            self.queue.statistics(),
            {"issued": 3, "called": 1, "waiting": 2}
        )

    def test_empty_statistics(self):
        self.assertEqual(
            self.queue.statistics(),
            {"issued": 0, "called": 0, "waiting": 0}
        )


if __name__ == "__main__":
    unittest.main()
