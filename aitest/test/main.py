from math_utils import add, multiply, factorial


def process_numbers(x, y):
    sum_result = add(x, y)
    product_result = multiply(x, y)
    fact_result = factorial(x)

    return {
        "sum": sum_result,
        "product": product_result,
        "factorial": fact_result
    }


if __name__ == "__main__":
    result = process_numbers(3, 4)
    print(result)