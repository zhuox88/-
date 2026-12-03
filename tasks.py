tasks = []

def add_task():
    title = input("任务标题: ")
    tasks.append({"title": title, "done": False})
    print(f"已添加: {title}")

def show_tasks():
    if not tasks:
        print("暂无任务")
        return
    for i, t in enumerate(tasks, 1):
        status = "✅" if t["done"] else "⬜"
        print(f"{i}. {status} {t['title']}")

def mark_done():
    show_tasks()
    idx = int(input("输入要标记完成的任务序号: ")) - 1
    if 0 <= idx < len(tasks):
        tasks[idx]["done"] = True
        print(f"已标记完成: {tasks[idx]['title']}")
    else:
        print("无效序号")

def delete_task():
    show_tasks()
    idx = int(input("输入要删除的任务序号: ")) - 1
    if 0 <= idx < len(tasks):
        removed = tasks.pop(idx)
        print(f"已删除: {removed['title']}")
    else:
        print("无效序号")

while True:
    print("\n====== 待办事项 ======")
    print("1. 添加任务")
    print("2. 查看所有任务")
    print("3. 标记完成")
    print("4. 删除任务")
    print("5. 退出")
    choice = input("请选择: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("再见！")
        break
    else:
        print("无效选择")