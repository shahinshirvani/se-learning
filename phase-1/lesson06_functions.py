def f(x):
    x = x + 1
    return x

def g(items):
    items.append(99)

n = 5
print(f(n)) # 6
print(n) # 5

nums = [1, 2]
print(g(nums)) # nothing print
print(nums) # [1,2,99]

# integers are imutable so it re assigned but list are mutable and can change 


def shipping_fee(subtotal, is_vip = False):

    if subtotal <= 0:
        return None

    if subtotal >= 500000:
        return 0
    
    if subtotal >= 150000:
        fee = 20000
    else:
        fee = 35000
        
        
    if is_vip:
        fee = fee // 2
    return fee

print(shipping_fee(0) == None)
print(shipping_fee(149999) == 35000)
print(shipping_fee(150000) == 20000)
print(shipping_fee(500000) == 0)
print(shipping_fee(149999, True) == 17500)  # VIP discount
print(shipping_fee(150000, True) == 10000)  # VIP discount
print(shipping_fee(200000) == 20000)        # is_vip defaults to False



def count_statuses(statuses):
    status_counts = {}
    for status in statuses:
        status_counts[status] = status_counts.get(status, 0) + 1
    return status_counts
        
    
statuses = ["preparing", "on_the_way", "delivered", "preparing", "cancelled", "delivered", "delivered"]
print(count_statuses(statuses) == {'preparing': 2, 'on_the_way': 1, 'delivered': 3, 'cancelled': 1})
statuses = []
print(count_statuses(statuses) == {})


def add_item(cart, item):
    new_cart = cart.copy()
    new_cart.append(item)
    return new_cart
cart = ['mill', 'tea']

new_cart = add_item(cart,'coffee')
print(f'The Returned list is: {new_cart} and original list is {cart}')
    