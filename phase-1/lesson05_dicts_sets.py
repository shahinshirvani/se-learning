prices = {"milk": 45000, "rice": 120000} 
print(prices.get("tea")) # None
print(prices.get("tea", 0)) # 0
print("45000" in prices) # False
print({1, 2, 2, 3}) # {1,2,3}
print(len(set("banana"))) # <class 'dict'>
print(type({})) # Set
# print(prices["tea"])   KeyError: 'tea'


orders = [
    {"id": 7781, "shop_id": 1, "total": 95000},
    {"id": 7782, "shop_id": 2, "total": 120000},
    {"id": 7783, "shop_id": 1, "total": 30000},
]



order_by_id = {order["id"]: order for order in orders}
print(order_by_id[7782]['total'])
order_id_9999 = order_by_id.get(9999)
if order_id_9999 is not None:
    print(order_id_9999['total'])
else:
    print('order 9999 not found')
    
total_by_shop = {}
for order in order_by_id:
    shop_id = order_by_id[order]["shop_id"]
    total = order_by_id[order]["total"]
    if shop_id in total_by_shop:
        total_by_shop[shop_id] += total
    else:
        total_by_shop[shop_id] = total
        
        
print(total_by_shop)

cart_A = {101, 205, 310, 101}
cart_B = {205, 412, 310}

print(cart_A & cart_B)
print(cart_A | cart_B)
print(cart_A - cart_B)
