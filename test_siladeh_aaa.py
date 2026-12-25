from siladeh_rules import final_price


def test_final_price():
    # Arrange
    price = 100
    discount = 20

    # Act
    result = final_price(price, discount)

    # Assert
    assert result == 80