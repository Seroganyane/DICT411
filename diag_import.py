import os
import crud
print('cwd=', os.getcwd())
print('crud file=', crud.__file__)
print('user tasks=', crud.get_tasks_per_user())
print('types=', [type(u.get('_id')) for u in crud.get_tasks_per_user()])
