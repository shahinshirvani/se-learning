prices = {"milk": 45000, "rice": 120000} 
print(prices.get("tea")) # None
print(prices.get("tea", 0)) # 0
print("45000" in prices) # False
print({1, 2, 2, 3}) # {1,2,3}
print(len(set("banana"))) # 3 because b a n and removed duplicated
print(type({})) # <class 'dict'> because this is sign of dict
# print(prices["tea"])   KeyError: 'tea'

statuses = ["preparing", "on_the_way", "delivered", "preparing", "cancelled", "delivered", "delivered"]
# Expected: {'preparing': 2, 'on_the_way': 1, 'delivered': 3, 'cancelled': 1}
status_counts = {}
for status in statuses:
    status_counts[status] = status_counts.get(status, 0) + 1
print(status_counts)

statuses = []
# Expected: {}
status_counts = {}
for status in statuses:
    status_counts[status] = status_counts.get(status, 0) + 1
print(status_counts)

orders = [
    {"id": 7781, "shop_id": 1, "total": 95000},
    {"id": 7782, "shop_id": 2, "total": 120000},
    {"id": 7783, "shop_id": 1, "total": 30000},
]



# order_by_id = {order["id"]: order for order in orders}
order_by_id = {}
for order in orders:
    order_by_id[order['id']] = order
print(order_by_id[7782]['total']) # Expected: 120000
order_id_9999 = order_by_id.get(9999)
if order_id_9999 is not None:
    print(order_id_9999['total'])
else:
    print('order 9999 not found') # Expected: order 9999 not found
    
total_by_shop = {}
for order in order_by_id:
    shop_id = order_by_id[order]["shop_id"]
    total = order_by_id[order]["total"]
    if shop_id in total_by_shop:
        total_by_shop[shop_id] += total
    else:
        total_by_shop[shop_id] = total
        
        
print(total_by_shop) # Expected: {1: 125000, 2: 120000}

list_a = [101, 205, 310, 101]
list_b = [205, 412, 310]

cart_A = set(list_a)
cart_B = set(list_b)

print(cart_A) # {205, 101, 310}
print(cart_A & cart_B) # {205, 310}
print(cart_A | cart_B) # {101, 310, 412, 205}
print(cart_A - cart_B) # {101}

# Edge case: cart B is empty
list_b = []
cart_B = set(list_b)

print(cart_A)          # Expected: {205, 101, 310}
print(cart_A & cart_B) # Expected: set()
print(cart_A | cart_B) # Expected: {205, 101, 310}
print(cart_A - cart_B) # Expected: {101, 205, 310}
