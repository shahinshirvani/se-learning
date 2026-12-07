def get_status(check):
    if check < 3:
        return "preparing"
    elif check < 5:
        return "on_the_way"
    return "delivered"

check = 1
while check <= 6:
    status = get_status(check)
    print(f"check {check}: {status}")
    if status == "delivered":
        print(f"delivered after {check} checks")
    check += 1
if status != "delivered":
    print("order not delivered after 6 checks")
    
    
# it did not break the while loop and should add break after the print on line 13

def get_status(check):
    if check < 3:
        return "preparing"
    elif check < 5:
        return "on_the_way"
    return "delivered"

check = 1
while check <= 6:
    status = get_status(check)
    print(f"check {check}: {status}")
    if status == "delivered":
        print(f"delivered after {check} checks")
        break
    check += 1
if status != "delivered":
    print("order not delivered after 6 checks")
    