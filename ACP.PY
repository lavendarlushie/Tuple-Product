def multiply_tuples(t1, t2):
    product = 1
    for num in t1 + t2:
        product *= num
    return product


tuple1 = (4, 3, 2, 2, -1, -18)
tuple2 = (2, 4, 8, 8, 3, 2, 9)

result = multiply_tuples(tuple1, tuple2)
print("Product of all numbers in both tuples:", result)