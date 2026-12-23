async def add_task(pool, title,
                   description=None,
                   priority=2):
    return await pool.execute(
        '''
            insert into tasks (title, description, priority)
            values ($1, $2, $3)
        ''',
        title, description, priority
    )

async def get_all_tasks(pool):
    tasks = await pool.fetch(
        'select * from tasks;'
    )
    return tasks


async def get_not_done_tasks(pool):
    return await pool.fetch(
        '''
            select * from tasks
            where is_done = false
            order by priority asc, id asc
        '''
    )


async def get_task(pool, task_id):
    return await pool.fetchrow(
        '''
            select * from tasks
            where id = $1
        ''',
        task_id
        )

async def update_title(pool, task_id, new_title):
    status=await pool.execute(
        '''
            update tasks
            set title = $1
            where id = $2
        ''',
        new_title, task_id
    )
    return status == 'UPDATE 1'

async def mark_as_done(pool, task_id):
    status = await pool.execute(
        '''
            update tasks
            set is_done = true
            where id = $1
        ''',
        task_id
    )
    return status == 'UPDATE 1'


async def delete_task(pool, task_id):
    status = await pool.execute(
        '''
            delete from tasks
            where id = $1
        ''',
        task_id
    )
    return status == 'UPDATE 1'



