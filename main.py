import os
from storage.filestorage import FileStorage
from services.task_service import TaskService

def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_FILE = os.path.join(BASE_DIR,'data', 'task.txt')

    storage = FileStorage(DATA_FILE)
    service = TaskService(storage)

    while True:
        print('=== Task Tracker ===')
        print('1 , ADD TASK')
        print('2, LIST TASK ')
        print('3, MARK TASK DONE')
        print('4, DELETE TASK')
        print('5, EXIT')

        user_choice = input("ENter choice from 1 to 5 ")

        if user_choice == '1':
            task_add = input('Enter the task want to add ').strip()
            ok,msg = service.add_task(task_add)
            print(msg)
        elif user_choice == '2':
            tasks = service.show_task()
            if not tasks:
                print('no task')
            else:
                for i in tasks:
                    status = '[x]' if i['done'] else ['']
                    print(f"{i['id']},{i['title']} {status}")
        elif user_choice == '3':
            user_input = input('Enter the task id to mark done ').strip()

            try:
                user_input = int(user_input)
            
            except ValueError:
                print('invalud task id')
                continue
            ok,msg = service.mark_done(user_input)
            print(msg)
        elif user_choice == '4':
            user_input = input("Enter task id to delete ")

            
            try:
                user_input = int(user_input)
            
            except ValueError:
                print('invalid id')
            
            ok,msg = service.delete_task(user_input)
            print(msg)
        elif user_choice == '5':
            print('bye')
            break
        else:
            print('invalid choice')

if __name__ == "__main__":
    main()
        

            
         