

from unittest import  TestCase

from list_intro  import *


class TodoListTest(TestCase):


    def test_that_no_task_in_todo_list(self):
    
        all_task  =  count_task()
        
        self.assertEquals(all_task, 0)
        
        
    def test_that_task_is_created(self):
    
        title = "Write Code"
        
        content  = "Write EOB's  assignment snacks"
        
        confirmation_code  = create_task(title, content,1)
        
        available_task = count_task()
        
        
        self.assertEquals(confirmation_code, 0)
        self.assertEquals(available_task, 1)
        
        

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    
        

