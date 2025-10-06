def calculate_product(numbers):
    product = 1
    for num in numbers:
        product *= num
    return product

my_tuple = (8,4,7)
result = calculate_product(my_tuple)
print("Product of all numbers in the tuple:", result)