
class Orange:

    # Constructor to initialize Orange objects
    def __init__(self, color, weight):
        self.color = color
        self.weight = weight

    # Method to display orange details
    def display(self):
        # TODO: Display orange color
        # TODO: Display orange weight


class Basket:

    # Constructor to initialize Basket objects
    def __init__(self):
        self.oranges = []

    # Method to add an orange to the basket
    def add_orange(self, orange):
        # TODO: Add orange to the basket
        # TODO: Print orange added message

    # Method to display basket contents
    def display_basket(self):
        # TODO: Print Basket Contents
        # TODO: Display each orange using a loop

    # Method to calculate total weight
    def total_weight(self):
        total = 0

        # TODO: Calculate total weight of all oranges
        # TODO: Display total weight


# Creating Orange objects
orange1 = Orange("Red", 150)
orange2 = Orange("Green", 120)
orange3 = Orange("Orange", 180)

# Creating a Basket object
basket = Basket()

# Interaction between objects
basket.add_orange(orange1)
basket.add_orange(orange2)
basket.add_orange(orange3)

# Displaying basket details
basket.display_basket()

# Calculating total weight
basket.total_weight()
