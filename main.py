from radar import check_violation,cars

if __name__ == "__main__":
    
    
  
  
    check_violation("ABC1234",94,"2024-01-01","Private","not")
    
    
    check_violation("XYZ5678",70,"2024-01-01","Truck","not")
    
    
    check_violation("ABC1234",85,"2024-01-02","Private","fastened")
    
    
    check_violation("PQR9999",50,"2024-01-02","Bus","fastened")
     
    if "ABC1234" in cars:
            car=cars["ABC1234"]
            total=car.get_total_fines()
            print(f"Plate:ABC1234")
            print(f"Total Fines:{total} EGP")
    