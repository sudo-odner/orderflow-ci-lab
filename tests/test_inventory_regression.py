from orderflow.inventory import Warehouse, allocate_order, release_order


def test_exact_stock_can_be_reserved_and_released():
    warehouse = Warehouse({"BOOK": 5})
    assert allocate_order(warehouse, "ORD-1", [{"sku": "BOOK", "quantity": 5}])
    assert warehouse.available == {"BOOK": 0}
    release_order(warehouse, "ORD-1")
    assert warehouse.available == {"BOOK": 5}
    assert warehouse.reserved == {}


def test_multiple_lines_cannot_overdraw_one_sku():
    warehouse = Warehouse({"BOOK": 5, "PEN": 2})
    items = [{"sku": "BOOK", "quantity": 3}, {"sku": "PEN", "quantity": 1},
             {"sku": "BOOK", "quantity": 3}]
    assert allocate_order(warehouse, "ORD-2", items) is False
    assert warehouse.available == {"BOOK": 5, "PEN": 2}
    assert warehouse.reserved == {}


def test_repeated_reference_cannot_consume_stock_twice():
    warehouse = Warehouse({"BOOK": 5})
    items = [{"sku": "BOOK", "quantity": 2}]
    assert allocate_order(warehouse, "ORD-3", items)
    assert allocate_order(warehouse, "ORD-3", items)
    assert warehouse.available == {"BOOK": 3}
    assert warehouse.reserved == {"ORD-3": {"BOOK": 2}}
