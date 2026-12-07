def get_status(check):
    if check < 3:
        return "preparing"
    elif check < 5:
        return "on_the_way"
    return "delivered"
check = 1
x = 2
while check <= 6:
    newStatus = get_status(check)
    print(f'check {check}: {newStatus}')
    if newStatus == 'delivered':
        print(f'delivered after {check} checks')
        break
    check+=1
    print(f'next check is {x} s')
    if x< 8: x += 3 
    else: x
    if check > 6 and newStatus != 'delivered':
        print('order not delivered after 6 checks')

print('----')
if get_status(check) != "delivered":
    print('print("order not delivered after 6 checks")')
    
# teammate
while check <= 6:
    status = get_status(check)
    print(f"check {check}: {status}")
    check += 1
    if status == "delivered":
        print(f"delivered after {check} checks")
    break
    
if get_status(check) != "delivered":
    print("order not delivered after 6 checks")