import pytest
from product import format_product_info


def test_format_product_info_output():
    result = format_product_info("P123", "Widget", 5, 9.99)

    assert "Product Information:" in result
    assert "ID        : P123" in result
    assert "Name      : Widget" in result
    assert "Quantity  : 5" in result
    assert "Price     : $9.99" in result


def test_negative_quantity_raises_error():
    with pytest.raises(ValueError, match="Quantity cannot be negative"):
        format_product_info("P123", "Widget", -1, 9.99)


def test_negative_price_raises_error():
    with pytest.raises(ValueError, match="Price cannot be negative"):
        format_product_info("P123", "Widget", 5, -10)


def test_price_formatting():
    result = format_product_info("P123", "Widget", 5, 9.999)
    assert "Price     : $10.00" in result