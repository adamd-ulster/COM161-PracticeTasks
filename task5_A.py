products = {
    "cat":6,
    "dog":10,
    "keyboard":99,
    "RAM":66666,
    }

def add_product(product: str, quantity: int) -> None:
    if len(products) != 0:
        #new
        if product not in products:
            products[product] = quantity
            print(f"Added {product} with quantity: {quantity}")
        else:
            #existing
            products[product] += quantity
            print(f"Updated {product} quantity by {quantity}")

def sell_product(product: str, quantity: int) -> None:
    if len(products) != 0:
            if product in products:
                products[product] -= quantity
                print(f"Sold {quantity} of {product}")
            elif products[product] == 0:
                print(f"{product} is not in stock!")
            else:
                print(f"Unknown product: {product}")

def display_products(products):
    for index, product in enumerate(products):
        print(index+1, "{}\nQuantity: {}\n".format(product, products.get(product)))

add_product("alien", 42)
sell_product("alien", 1)
display_products(products)