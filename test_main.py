
from main import Orange, Basket


# Test Case 1: Create Orange object
def test_orange_creation():
    orange = Orange("Red", 150)

    assert orange.color == "Red"
    assert orange.weight == 150


# Test Case 2: Create Basket object
def test_basket_creation():
    basket = Basket()

    assert basket.oranges == []


# Test Case 3: Add orange to basket
def test_add_orange():
    basket = Basket()
    orange = Orange("Green", 120)

    basket.add_orange(orange)

    assert len(basket.oranges) == 1
    assert basket.oranges[0] == orange


# Test Case 4: Add multiple oranges
def test_multiple_oranges():
    basket = Basket()

    basket.add_orange(Orange("Red", 150))
    basket.add_orange(Orange("Green", 120))
    basket.add_orange(Orange("Orange", 180))

    assert len(basket.oranges) == 3


# Test Case 5: Display orange details
def test_display_orange(capsys):
    orange = Orange("Red", 150)

    orange.display()

    output = capsys.readouterr().out

    assert "Orange Color: Red" in output
    assert "Orange Weight: 150 grams" in output


# Test Case 6: Display basket contents
def test_display_basket(capsys):
    basket = Basket()

    basket.add_orange(Orange("Red", 150))
    basket.add_orange(Orange("Green", 120))

    basket.display_basket()

    output = capsys.readouterr().out

    assert "Basket Contents:" in output
    assert "Orange Color: Red" in output
    assert "Orange Color: Green" in output


# Test Case 7: Calculate total weight
def test_total_weight(capsys):
    basket = Basket()

    basket.add_orange(Orange("Red", 150))
    basket.add_orange(Orange("Green", 120))
    basket.add_orange(Orange("Orange", 180))

    basket.total_weight()

    output = capsys.readouterr().out

    assert "Total Weight: 450 grams" in output
