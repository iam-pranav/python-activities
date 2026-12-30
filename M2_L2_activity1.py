total_task = 4

task_iterator = 1

task_name = ''

while task_iterator <= total_task:
    
    if task_iterator == 1: task_name = 'Wake up'
    elif task_iterator == 2: task_name = 'Fold your blanket'
    elif task_iterator == 3: task_name = 'Brush your teeth'
    elif task_iterator == 4: task_name = 'Bath yourself'
    
    feedback = input(f"Tell me about: {task_name} (yes/no)\n")
    
    if feedback.lower() == 'yes':
        task_iterator += 1
        print("Great, you're doing good\n")
    else:
        print(f"No issue just {task_name}, then check again\n")
    
if task_iterator > total_task: task_iterator -= 1

print("=======Today's Summary=========")
print(f"Well done you've completed {task_iterator} out of {total_task} tasks.\n")


