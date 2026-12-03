import json

TASKS_FILE = "tasks.json"

def load_tasks():
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("任务文件损坏，初始化为空")
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def add_task(tasks):
    title = input("任务标题: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"已添加: {title}")

def show_tasks(tasks):
    if not tasks:
        print("暂无任务")
        return
    for i, t in enumerate(tasks, 1):
        status = "✅" if t["done"] else "⬜"
        print(f"{i}. {status} {t['title']}")

def mark_done(tasks):
    show_tasks(tasks)
    try:
        idx = int(input("输入要标记完成的任务序号: ")) - 1
        tasks[idx]["done"] = True
        save_tasks(tasks)
        print(f"已标记完成: {tasks[idx]['title']}")
    except (ValueError, IndexError):
        print("无效序号")

def delete_task(tasks):
    show_tasks(tasks)
    try:
        idx = int(input("输入要删除的任务序号: ")) - 1
        removed = tasks.pop(idx)
        save_tasks(tasks)
        print(f"已删除: {removed['title']}")
    except (ValueError, IndexError):
        print("无效序号")

def main():
    tasks = load_tasks()
    while True:
        print("\n====== 待办事项 ======")
        print("1. 添加任务")
        print("2. 查看所有任务")
        print("3. 标记完成")
        print("4. 删除任务")
        print("5. 退出")
        choice = input("请选择: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("再见！")
            break
        else:
            print("无效选择")

main()