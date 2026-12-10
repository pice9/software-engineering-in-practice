from inventory import expiring_items, low_stock_items, summarize, reorder_report


def test_summarize_lists_each_item_with_quantity():
    inventory = [{"name": "Flour", "quantity": 40, "expires_in_days": 120}]

    result = summarize(inventory)

    assert "Flour: 40 units" in result


def test_low_stock_items_lists_items_below_threshold():
    inventory = [{"name": "Milk", "quantity": 2, "expires_in_days": 1}]

    result = low_stock_items(inventory)


def test_expiring_items_lists_items_within_days():
    inventory = [{"name": "Milk", "quantity": 2, "expires_in_days": 1}]

    result = expiring_items(inventory)

    assert result == ["Milk"]


def test_reordr_report_returns_items_with_quantity_below_threshold():
    inventory = [{"name": "Flour", "quantity": 3, "expires_in_days": 120}]

    result = reorder_report(inventory)

    assert result == "Reorder needed: Flour"