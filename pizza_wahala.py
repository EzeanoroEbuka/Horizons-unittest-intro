
#Functionalities


def get_number_of_slice(pizza_type):

    match(pizza_type):
        case "sapa" : return 4
    
        case "smallMoney": return 6
        
        case "bigBoys": return 8
 
        case "odogwu": return 12
    
        case _: raise ValueError("Invalid Pizza Type")
        
        
def get_price_of_pizza_type(pizza_type):

    match pizza_type:
        case "sapa" : return 2_000.00
    
        case "smallMoney": return 2_400.00
        
        case "bigBoys": return 3_000.00
 
        case "odogwu": return 4_200.00
        
        case _: raise ValueError("Invalid Pizza Type")
        
     
     
def calculate_number_of_box(guests, pizza_type):

    number_of_slice =  get_number_of_slice(pizza_type)
    
    number_of_box =  guests // number_of_slice
    
    if guests % number_of_slice == 0:
    
        return number_of_box
        
    else: return number_of_box +1
    
    
    
    
def calculate_left_over_slice(guest, pizza_type):

    number_of_slice =  get_number_of_slice(pizza_type)
    
    left_over  = number_of_slice - (guest % number_of_slice)
    
    if left_over == number_of_slice:
    
        return 0
        
    return left_over
        
        
        
        
        
def calculate_pizza_price(boxes, pizza_type):

    price_per_box =  get_price_of_pizza_type(pizza_type)
    
    return price_per_box * boxes
        
        
        
        
        
        
        


