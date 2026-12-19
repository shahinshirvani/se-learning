print(7 == 7.0) # Predict: True they have different class but the value is equal
print(7 == "7") # Perdict False  as they have different class
print(not (3 > 2 and 2 > 5)) # Predict: True
print(bool(0), bool(""), bool("False"), bool([])) # False, False, True, False
print(10 > 5 > 2) # Predict: True

def shipping_calculation(subtotals, vip_flags):
    if subtotals >= 500000:
        shipping_fee = 0
    elif subtotals >= 150000:
        shipping_fee = 20000
    elif  150000 > subtotals > 0:
        shipping_fee = 35000
    else:
        shipping_fee = None
    if shipping_fee and vip_flags:
        shipping_fee = shipping_fee // 2
    print(f"subtotals: {subtotals} | VIP: {vip_flags} | Shipping: {shipping_fee}")

subtotals = [500_000,500_000,150000,150000,0,0,-1,-1,149999,149999,499999,499999]
vip_flags = [True,False,True,False,True,False,True,False,False,True,True,False]
for subtotals, vip_flags in zip(subtotals,vip_flags):
    shipping_calculation(subtotals,vip_flags)
# predict shipping with subtotals 150000 and vip_flags true is 10000
# predict shipping with subtotals 149999 and vip_flags true is 17500
# predict shipping with subtotals -1 and vip_flags true is None
# predict shipping with subtotals 0 and vip_flags true is None


subtotals = 600000
if subtotals >= 500000:
    shipping = 0
elif subtotals >= 150000:
    shipping = 20000
else:
    shipping = 35000
print(shipping)

# it is wrong because shipping should be shipping should 0 but because the first condition is True so the it did not reach the second condition
# I fixed and removed the buggy version

# for running subtotals = "150000" TypeError: '>=' not supported between instances of 'str' and 'int'
# for running subtotals = None TypeError: '>=' not supported between instances of 'NoneType' and 'int'

# Why doesn't if shipping_fee and vip_flags: crash when shipping_fee is None: because shipping_fee is None mean it is false so never reach to if 

# In Trap 1, 45000 == "45000" silently returned False, but "150000" >= 500000 crashes. Which behavior is safer in a production shop, and why?: the second one. it is better to crashed that we do not understand the issue