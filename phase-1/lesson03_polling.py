def get_status(check):
    if check < 3:
        return "preparing"
    elif check < 5:
        return "on_the_way"
    return "delivered"
check = 1
wait = 2
while check <= 6:
    newStatus = get_status(check)
    print(f'check {check}: {newStatus}')
    if newStatus == 'delivered':
        print(f'delivered after {check} checks')
        break
    check+=1
    if check > 6 and newStatus != 'delivered':
        print('order not delivered after 6 checks')
        break
    print(f'next check in {wait} s')
    if wait< 8: wait += 3