import asyncio

from db import get_connection, create_tables 
from tasks_repo import add_task, get_all_tasks, get_task, get_not_done_tasks, update_title, mark_as_done, delete_task


async def main():
    async with get_connection() as pool:
        await create_tables(pool)
        while True:
            print('''
            ===== TODO =====
            1. Show all tasks
            2. Show not done tasks
            3. Add a task
            4. Show one task
            5. Change a title
            6. Mark as done
            7. Delete a task
            0. Exit

            ''')
            choose = input('Choose: ')

            if choose == '1':
                data = await get_all_tasks(pool)

                if not data:
                    print('No tasks')

                for task in data:
                    status = f'{"❌" if not task["is_done"] else "✅"}'
                    priority = ''
                    if task['priority'] == 1:
                        priority = 'high'
                    elif task['priority'] == 2:
                        priority = 'medium'
                    else:
                        priority = 'low'
                    print(status + ' ' + task['title'] + ' ' + f'({priority})')

            elif choose == '2':
                data = await get_not_done_tasks(pool)

                if not data:
                    print('No tasks')

                for task in data:
                    status = f'{"❌" if not task["is_done"] else "✅"}'
                    priority = ''
                    if task['priority'] == 1:
                        priority = 'high'
                    elif task['priority'] == 2:
                        priority = 'medium'
                    else:
                        priority = 'low'
                    print('❌ ' + task['title'] + ' ' + f'({priority})')

            elif choose == '3':
                title = input('Enter task title: ')
                description = input('Enter task description: ')
                priority = int(input('Enter task priority from 1 to 3: '))

                response = await add_task(pool, title, description, priority)
                print('Task added!' if response == 'INSERT 0 1' else 'ERROR')

            elif choose == '4':
                task_id = int(input('Enter task id: '))
                task = await get_task(pool, task_id)

                if not task:
                    print('Task not found')
                else:
                    status = f'{"❌" if not task["is_done"] else "✅"}'
                    print(f"{status} {task['id']}. {task['title']} | {task['description']} | priority: {task['priority']}")

            elif choose == '5':
                task_id = int(input('Enter task id: '))
                new_title = input('Enter new title: ')
                response = await update_title(pool, task_id, new_title)
                print('Title updated!' if response else 'Task not found!')

            elif choose == '6':
                task_id = int(input('Enter task id: '))

                response = await mark_as_done(pool, task_id)
                print('Marked as done!' if response else 'Task not found')

            elif choose == '7':
                task_id = int(input('Enter task id: '))

                response = await delete_task(pool, task_id)
                print('Task deleted!' if response else 'Task not found')

            elif choose == '0':
                print('Bye!')
                break


asyncio.run(main())