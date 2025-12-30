import os 
class FileStorage:
    def __init__(self,filepath):
        self.filepath = filepath

        folder = os.path.dirname(self.filepath)
        if folder:
            os.makedirs(folder,exist_ok=True)

    

    def load_tasks(self):
        tasks = []

        try:
            with open(self.filepath, 'r') as file:
                for i in file:
                    i = i.strip()
                    if not i:
                        continue
                    id,title,done = i.split(',')
                    new_task = {
                    'id' : int(id),
                    'title': title,
                    'done': True if done == 'True' else False 
                    }
                    tasks.append(new_task)

        except FileNotFoundError:
            pass    
        return tasks
    
    def save_tasks(self,tasks):
        with open(self.filepath, 'w') as file:
            for task in tasks:
                file.write(f"{task['id']},{task['title']},{task['done']}\n")


        