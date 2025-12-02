class Product:
    def __init__(self, id=None, name=None):
        self.id = id
        self.name = name
        self.__quantity = None
        self.price = None

    def set_discounted_price(self):
        if self.__quantity > 5:
            self.price = self.price - 1000
        elif self.__quantity > 2:
            self.price = self.price - 1000
        else:
            self.price = self.price - 100

    # get property - read
    @property
    def get_quantity(self):
        return self.__quantity

    # set property - write
    @get_quantity.setter
    def set_quantity(self, qty):
        if qty > 0:
            self.__quantity = qty
        else:
            print("invalid quantity. please set greater than 0")
