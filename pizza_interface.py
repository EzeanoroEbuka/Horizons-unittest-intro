

#Main 

from  pizza_wahala import *



def main():

    print("Welcome to Iya Scambira Pizza")
    
    
    print("""
    
    
     Pizza type     Number of Slices    Price per Box
     
     Sapa Size          4                   2,000
     
     Small Money        6                   2,400
     
     Big Boys           8                   3,000
     
    Odogwu             12                   4,200

    
    """)
    
    
    
    guest = int(input("Enter Number of guest: "))
    
    pizza_type = input("Enter Pizza Type: ")
    
    
    boxes  = calculate_number_of_box(guest, pizza_type)
    
    
    left_over  = calculate_left_over_slice(guest, pizza_type)
    
    total_amount  = calculate_pizza_price(boxes, pizza_type)
    
    print("\t\tRECEIPT")
    print(f"Number of Boxes Purchased is {boxes}\nNumber of Left Over is : {left_over}\nTotal Amount: {total_amount}")
    
   
   


main()
    
    
    
