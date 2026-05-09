#Todo List 


# A Todo List contains (title  and content) 

#create a central container or storage for saving tasks 

#collect title from the user through the terminal 

#save the title in a reference called title 

#collect  content from the user through the terminal 

#save the content in another reference called content 

#create a task using the title and the content inputted 

#save the task in the central storage created above


task_list = []

id_count = 1

def count_task():

    return  len(task_list)


def create_task(title, content,id_count):

    new_list =  [id_count, title, content]
    
    task_list.append(new_list)

    id_count += 1
    
    return 0
    
    
    






