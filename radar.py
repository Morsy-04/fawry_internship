from car import Car

cars={}
def check_violation(plate,speed,date,car_type,seatbelt_status):
    if plate not in cars:
        cars[plate] = Car(plate, 0)

    car=cars[plate]
    speed_limits = {'Truck':60,'Private':80,'Bus': 70}
    speed_limit=speed_limits.get(car_type,80)
    
    violations = []
    total_fine = 0
    
    # Check speed violation
    if speed>speed_limit:
        speed_fine=300
        violations.append(f"- speed of {speed} exceeded max allowed {speed_limit} : {speed_fine} EGP")
        total_fine+=speed_fine
    
    # Check seatbelt violation
    if seatbelt_status=='not':
        seatbelt_fine=100
        violations.append(f"- Seatbelt not fastened : {seatbelt_fine} EGP")
        total_fine+=seatbelt_fine
    if violations:
        car.add_fine(total_fine)
        print(f"Traffic for car {plate}")
        print(f"Total amount: {total_fine} EGP")
        print("Violations:")
        for violation in violations:
            print(violation)
        return True, total_fine
    
    return False, 0
    