nums = [10, 20, 30, 40, 50]
print(nums[-2]) #40
print(nums[1:4]) #[20,30,40]
print(nums[3:]) #[40,50]
print(len(nums[1:4])) #3
# print(nums[5])   # error index of range
# predict the error type and message, then comment this line out


nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)    # what do you think this prints? Predict before running.
#[1,3] it changed the original list, and if want to use it again it makes bug if we need the original list

a = [1, 2, 3]
b = a            # NOT a copy: both names point to the same list
b.append(4)
print(a)         # [1, 2, 3, 4]
# my predict: [1,2,3,4] because b is not a copy of a and both pointed to one list which make bugs


# statuses = ["preparing", "on_the_way", "delivered", "preparing", "cancelled", "delivered", "delivered"]
# for i in statuses:
    
print('---')
prices = [45000, 120000, 30000, 15000]
quantities = [2, 1, 0, 3]
names = ["milk", "rice", "tea", "salt"]
total = 0
zero_quantities_product =[]
for i in range(len(names)):
    if quantities[i]==0:
        zero_quantities_product.append(names[i])
    total += prices[i]*quantities[i]
print(total)
print(zero_quantities_product)