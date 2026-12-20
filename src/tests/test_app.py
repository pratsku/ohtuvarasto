"""Tests for the warehouse web application."""

import unittest

from app import create_app


class TestWarehouseApp(unittest.TestCase):
    """Test warehouse creation and stock operations through HTTP routes."""

    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def create_warehouse(self, name="Main", capacity="10"):
        """Create a warehouse through its HTTP endpoint."""
        return self.client.post(
            "/warehouses",
            data={"name": name, "capacity": capacity},
        )

    def test_create_multiple_warehouses(self):
        """Allow creating more than one warehouse."""
        self.create_warehouse("Main", "10")
        self.create_warehouse("Spare", "5")

        response = self.client.get("/")

        self.assertIn(b"Main", response.data)
        self.assertIn(b"Spare", response.data)

    def test_reject_empty_name_and_invalid_capacity(self):
        """Reject missing names and non-positive or non-numeric capacities."""
        response = self.create_warehouse("  ", "10")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"name cannot be empty", response.data)

        for capacity in ("0", "-1", "not a number", "nan", "inf"):
            with self.subTest(capacity=capacity):
                response = self.create_warehouse("Main", capacity)
                self.assertEqual(response.status_code, 400)
                self.assertIn(
                    b"Capacity must be a positive number",
                    response.data,
                )

    def test_list_shows_capacity_and_empty_stock(self):
        """Show capacity and a zero balance for a new warehouse."""
        self.create_warehouse("Main", "10")

        response = self.client.get("/")

        self.assertIn(b"Main", response.data)
        self.assertIn(b"Capacity: 10", response.data)
        self.assertIn(b"Current stock: 0", response.data)

    def test_add_items(self):
        """Increase the stock balance when adding a valid amount."""
        self.create_warehouse()

        response = self.client.post("/warehouses/0/add", data={"amount": "4"})

        self.assertEqual(response.status_code, 302)
        self.assertIn(b"Current stock: 4", self.client.get("/").data)

    def test_remove_items(self):
        """Decrease the stock balance when removing a valid amount."""
        self.create_warehouse()
        self.client.post("/warehouses/0/add", data={"amount": "6"})

        response = self.client.post(
            "/warehouses/0/remove",
            data={"amount": "2"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            b"Current stock: 4",
            self.client.get("/").data,
        )

    def test_reject_invalid_amounts(self):
        """Reject empty, non-positive, and non-finite stock amounts."""
        self.create_warehouse()
        for operation in ("add", "remove"):
            for amount in ("", "0", "-1", "invalid", "nan", "inf"):
                with self.subTest(operation=operation, amount=amount):
                    response = self.client.post(
                        f"/warehouses/0/{operation}",
                        data={"amount": amount},
                    )
                    self.assertEqual(response.status_code, 400)
                    self.assertIn(
                        b"Amount must be a positive number",
                        response.data,
                    )

    def test_reject_addition_over_capacity(self):
        """Keep the balance unchanged when an addition exceeds capacity."""
        self.create_warehouse()

        response = self.client.post("/warehouses/0/add", data={"amount": "11"})

        self.assertEqual(response.status_code, 400)
        self.assertIn(
            b"exceeds the warehouse&#39;s available capacity",
            response.data,
        )
        self.assertIn(b"Current stock: 0", response.data)

    def test_reject_removal_over_stock(self):
        """Keep the balance unchanged when a removal exceeds available stock."""
        self.create_warehouse()
        self.client.post("/warehouses/0/add", data={"amount": "3"})

        response = self.client.post(
            "/warehouses/0/remove",
            data={"amount": "4"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"exceeds the current stock", response.data)
        self.assertIn(b"Current stock: 3", response.data)


if __name__ == "__main__":
    unittest.main()
