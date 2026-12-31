import unittest

from warehouse import Warehouse


class WarehouseTests(unittest.TestCase):
    def test_drives(self):
        warehouse = Warehouse(["...", "..."])
        warehouse.add("Ada", 0, 0, "E")
        warehouse.send("Ada", "FFRF")
        self.assertEqual(warehouse.where("Ada"), (1, 2, "S"))

    def test_stops_at_a_shelf(self):
        warehouse = Warehouse([".#."])
        warehouse.add("Ada", 0, 0, "E")
        warehouse.send("Ada", "F")
        self.assertEqual(warehouse.where("Ada"), (0, 0, "E"))
