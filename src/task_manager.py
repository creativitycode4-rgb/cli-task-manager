# src/task_manager.py
import argparse
from .storage import load_tasks, save_tasks
from .models import Task
from colorama import init, Fore, Style
from tabulate import tabulate

init(autoreset=True)  # يفعّل دعم الألوان على Windows تلقائياً


def get_next_id(tasks):
    return max((t.id for t in tasks), default=0) + 1


def cmd_add(args, tasks):
    task = Task(
        id=get_next_id(tasks),
        title=args.title,
        description=args.description or '',
        priority=args.priority,
    )
    tasks.append(task)
    save_tasks(tasks)
    print(f'✅ تمت إضافة المهمة [{task.id}]: {task.title}')


def build_parser():
    parser = argparse.ArgumentParser(prog='task-manager')
    sub = parser.add_subparsers(dest='command')

    p_add = sub.add_parser('add', help='إضافة مهمة جديدة')
    p_add.add_argument('title')
    p_add.add_argument('--priority', '-p', choices=['high', 'medium', 'low'], default='medium')
    p_add.add_argument('--description', '-d', default='')

    p_list = sub.add_parser('list', help='عرض المهام')
    p_list.add_argument('--filter', choices=['pending', 'done'])
    p_list.add_argument('--priority', choices=['high', 'medium', 'low'])

    p_done = sub.add_parser('done', help='تعيين مهمة كمنجزة')
    p_done.add_argument('id', type=int)

    p_delete = sub.add_parser('delete', help='حذف مهمة')
    p_delete.add_argument('id', type=int, nargs='?')
    p_delete.add_argument('--done', action='store_true', help='حذف كل المهام المنجزة')

    p_search = sub.add_parser('search', help='بحث عن مهمة')
    p_search.add_argument('keyword')

    return parser


def cmd_list(args, tasks):
    filtered = tasks
    if args.filter:
        filtered = [t for t in filtered if t.status == args.filter]
    if args.priority:
        filtered = [t for t in filtered if t.priority == args.priority]

    if not filtered:
        print(Fore.YELLOW + '📭 لا توجد مهام مطابقة.')
        return

    priority_colors = {'high': Fore.RED, 'medium': Fore.YELLOW, 'low': Fore.GREEN}
    rows = []
    for t in filtered:
        status_icon = '✅' if t.status == 'done' else '⏳'
        color = priority_colors[t.priority]
        rows.append([t.id, status_icon, color + t.priority + Style.RESET_ALL, t.title])

    print(tabulate(rows, headers=['ID', 'الحالة', 'الأولوية', 'العنوان'], tablefmt='rounded_outline'))


def cmd_done(args, tasks):
    for t in tasks:
        if t.id == args.id:
            t.status = 'done'
            save_tasks(tasks)
            print(Fore.GREEN + f'✅ تم إكمال المهمة: {t.title}')
            return
    print(Fore.RED + f'❌ لا توجد مهمة بالرقم {args.id}')


def cmd_delete(args, tasks):
    if args.done:
        remaining = [t for t in tasks if t.status != 'done']
        removed = len(tasks) - len(remaining)
        save_tasks(remaining)
        print(Fore.GREEN + f'🗑️  تم حذف {removed} مهمة منجزة.')
        return
    remaining = [t for t in tasks if t.id != args.id]
    if len(remaining) == len(tasks):
        print(Fore.RED + f'❌ لا توجد مهمة بالرقم {args.id}')
        return
    save_tasks(remaining)
    print(Fore.GREEN + f'🗑️  تم حذف المهمة رقم {args.id}')


def cmd_search(args, tasks):
    results = [t for t in tasks if args.keyword.lower() in t.title.lower()]
    if not results:
        print(Fore.YELLOW + f'🔍 لا نتائج لـ: {args.keyword}')
        return
    for t in results:
        print(f'[{t.id}] {t.title}')


COMMANDS = {
    'add': cmd_add,
    'list': cmd_list,
    'done': cmd_done,
    'delete': cmd_delete,
    'search': cmd_search,
}


def main():
    parser = build_parser()
    args = parser.parse_args()
    tasks = load_tasks()

    if args.command in COMMANDS:
        COMMANDS[args.command](args, tasks)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()