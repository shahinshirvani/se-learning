nums = [10, 20, 30, 40, 50]
print(nums[-2]) #40
print(nums[1:4]) #[20,30,40]
print(nums[3:]) #[40,50]
print(len(nums[1:4])) #3
# print(nums[5])   # IndexError: list index out of range
# predict the error type and message, then comment this line out

nums = [2, 4, 6, 8]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
# what do you think this prints? Predict before running.
#[4,8] items get skiped by doing this. the list will start by 4 at index 0 but the loop is in index 1 so it start with 6 and it skipped 4

a = [1, 2, 3]
b = a            # NOT a copy: both names point to the same list
b.append(4)
print(a)         # [1, 2, 3, 4]
# my predict: [1,2,3,4] because b is not a copy of a and both pointed to one list which make bugs


statuses = ["preparing", "on_the_way", "delivered", "preparing", "cancelled", "delivered", "delivered"]
unique_status = []
delivered_count = 0
first_cancelled = None
count = {}
for i, status in enumerate(statuses):
    count[status] = count.get(status,0) + 1
    if status == 'delivered':
        delivered_count += 1
    if status not in unique_status:
        unique_status.append(status)
    if status == 'cancelled' and first_cancelled == None:
        print(f'The first index of cancel is {i}')
        first_cancelled = i
if first_cancelled is None:
    print('no cancelled orders')
    
print(f'Delivered Count is {delivered_count}') # 3
print(f'unique status is: {unique_status}') # "preparing", "on_the_way", "delivered", "cancelled"
print(count) # will be {} if status has no item
    
print('---')
prices = [45000, 120000, 30000, 15000]
quantities = [2, 1, 0, 3]
names = ["milk", "rice", "tea", "salt"]
total = 0
zero_quantities_product =[]
for i, name in enumerate(names):
    if quantities[i]==0:
        zero_quantities_product.append(name)
    total += prices[i]*quantities[i]
print(total)
print(zero_quantities_product)