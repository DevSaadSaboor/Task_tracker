from storage.filestorage import FileStorage
# FileStorage.load_tasks()

class TaskService:
    def __init__(self,storage):
        self.storage = storage
        self.tasks = self.storage.load_tasks()


    def  _find_task(self,task_id):
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None
        
    def add_task(self, title):
        if not title:
            return False,'Enter Title'
        next_id = 1 if not self.tasks else max(t['id'] for t in self.tasks) +1 

        new_task = {
            "id" : next_id,
            "title" : title,
            "done" : False 
        }
        self.tasks.append(new_task)
        self.storage.save_tasks(self.tasks)
        return True,'Task added'
    def show_task(self):
        return self.tasks

    def mark_done(self,task_id):
        task_found = self._find_task(task_id)
        if not task_found:
            return False, 'not found'
        
        task_found['done'] = True
        self.storage.save_tasks(self.tasks)

        return True,'Mark done'
    def delete_task(self, task_id):
        task_found = self._find_task(task_id)
        if not task_found:
            return False, 'not found'
        self.tasks.remove(task_found)
        self.storage.save_tasks(self.tasks)
        return True, 'deleted successfully'
        

        