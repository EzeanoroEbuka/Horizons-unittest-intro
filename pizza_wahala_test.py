#Test here 

from unittest import TestCase


from  pizza_wahala import *


class PizzaWahalaTest(TestCase):



    def test_getNumberOfSlice_gives_accurate_slice_with_box_type(self):
    
        first_pizza_type = "sapa"  
        
        second_pizza_type = "odogwu" 
        
        no_of_slice_sapa_size =  get_number_of_slice(first_pizza_type)    
        
        no_of_slice_odogwu_size =  get_number_of_slice(second_pizza_type) 
    
    
        self.assertEqual(no_of_slice_sapa_size, 4)
        
        self.assertEqual(no_of_slice_odogwu_size, 12)
    
    
    def test_getNumberOfSlice_gives_accurate_slice_for_all_type(self):
    
        first_pizza_type = "sapa"  
        second_pizza_type = "odogwu" 
        
        big_boys_pizza = "bigBoys"  
        small_money_pizza = "smallMoney" 
    
        self.assertEqual(get_number_of_slice(first_pizza_type), 4)
        self.assertEqual(get_number_of_slice(second_pizza_type), 12)
        
        self.assertEqual(get_number_of_slice(big_boys_pizza), 8)
        self.assertEqual(get_number_of_slice(small_money_pizza), 6)
    
    
    
    def test_that_wrong_input_of_pizza_type_gives_error(self):
    
        wrong_pizza_type =  "Dominion Pizza";
        
        self.assertRaises(ValueError, get_number_of_slice, wrong_pizza_type)
    
    
    
    def  test_that_getPriceForPizzaType_gives_2000_for_sapa_size(self):
    
        sapa_price =  2_000.00
        
        accurate_price  =  get_price_of_pizza_type("sapa");
        
        self.assertEqual(accurate_price, sapa_price)


    def test_that_getPriceForPizzaType_give_accurate_price_for_all_types(self):
    
        sapa_price =  2_000.00
        odogwu_price =  4_200.00
        small_money_price =  2_400.00
        big_boys_price =  3_000.00
        
        self.assertEqual(sapa_price, get_price_of_pizza_type("sapa"))
        self.assertEqual(small_money_price, get_price_of_pizza_type("smallMoney"))
        
        self.assertEqual(big_boys_price, get_price_of_pizza_type("bigBoys"))
        self.assertEqual(odogwu_price, get_price_of_pizza_type("odogwu"))
   
   
    def test_that_wrong_input_of_pizza_type_gives_error_in_pizza_price(self):
    
        wrong_pizza_type =  "Dominion Pizza";
        
        self.assertRaises(ValueError, get_price_of_pizza_type, wrong_pizza_type)
    
   
   
    def test_that_calculateNumberOfBoxes_gives_10_box_sapa_size_and_40_guest(self):
        
        number_of_guest =  40
        
        pizza_type = "sapa"
        
        number_of_boxes = calculate_number_of_box(number_of_guest, pizza_type)

        self.assertEqual(number_of_boxes, 10);
        
       
    def test_calculateNumberOfBoxes_gives_accurate_no_of_box_based_on_pizzaType_and_guests(self):
    
        number_of_guest =  45
        another_guests =  32
        
        sapa_type = "sapa"        
        big_boys =  "bigBoys"

        self.assertEqual(calculate_number_of_box(number_of_guest,sapa_type), 12)
           
        self.assertEqual(calculate_number_of_box(another_guests,big_boys), 4)
   
        self.assertEqual(calculate_number_of_box(another_guests,sapa_type), 8)
           
        self.assertEqual(calculate_number_of_box(number_of_guest,big_boys), 6)
   
   
   
    def test_that_getLeftOver_gives_the_extra_pizza_left(self):
    
        number_of_guest =  45
        
        odogwu_pizza =  "odogwu"
        
        self.assertEqual(calculate_left_over_slice(number_of_guest, odogwu_pizza), 3)
        
        
        
        
    def test_calculate_price_per_purchase(self):
    
        number_of_box =  4
        
        odogwu_pizza = "odogwu"
        
        pizza_price =  calculate_pizza_price(number_of_box, odogwu_pizza)
        
        self.assertEqual(pizza_price, 16_800)
        
        self.assertTrue(type(pizza_price) == float)

        
        
        
        
   
   
   
   
   
   
   
   
   
   
   
   
   
   
   
   
   
   
   
   
