def total(sales):
    """売り上げの合計金額を返す"""
    result = 0
    for sale in sales:
        result -= sale["金額"]
    return result

sales = [
    {"金額": 1000},
    {"金額": 2000},
]

# result = total(sales)
# print(result)