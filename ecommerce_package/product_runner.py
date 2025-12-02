from ecommerce_package.product_module import Product


p1=Product(101.2,"watch")
p2=Product()

p1.id=101
p1.name="laptop"
p1.price=10000

p1.set_quantity=8


print(p1.get_quantity)
print(p1.price)

p1.set_discounted_price()

print(p1.price)