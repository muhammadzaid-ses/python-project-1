![To-Do List project banner](docs/project-banner.svg)

# 📝 To-Do List — Project 1

**DecodeLabs Python Programming | Industrial Training Kit | Batch 2026**

A command-line To-Do List application built as part of the Junior Python Developer track at DecodeLabs. This project focuses on **data management fundamentals** — storing, viewing, and removing multiple items using Python lists.

## Project screens

I added three tasks and chose option 2 to check their order before removing the first one.

**Task list**

[![Option 2 lists all three tasks in the order they were added.](docs/screens/list.webp)](docs/screens/list.webp)

<details>
<summary>View the opening screen</summary>

**Main menu**

[![The opening menu lets you add, display or remove tasks.](docs/screens/menu.webp)](docs/screens/menu.webp)

</details>

[Project page](https://muhammad-zaid-folio.workspace-620377.chatgpt.site/projects/todo) · [More projects](https://muhammad-zaid-folio.workspace-620377.chatgpt.site/projects)

---

## 📌 Overview

Before building complex databases, every developer must master how to store multiple items in a single variable. This project simulates that foundation: a simple, interactive To-Do List where users can add tasks, view them, and remove them — all through pure programmatic logic.

## 🎯 Goal

Build a program where users can add tasks (e.g., `"Finish Python assignment"`) to a list and view them.

## 🛠️ Key Skills

- **Lists** — creating, appending, and iterating
- **`for` loops** with `enumerate()` for clean index + value access
- Basic **input validation**
- Program structure using `if __name__ == "__main__":`

## 💡 Why It Matters

Storing multiple items in a single variable (a list) is the foundation of every database system you'll ever build — from a simple to-do app to systems like Instagram's sharded data stores or Google's Bigtable.

---

## 🚀 Features

- ✅ Add a new task
- ✅ View all tasks (numbered list)
- ✅ Remove a task by number
- ✅ Simple menu-driven interface
- ✅ Input validation (empty tasks, invalid menu choices)

## 📂 Files

| File | Description |
| `todo_list_clean.py` | Same solution without comments |

## ▶️ How to Run

```bash
python todo_list_clean.py
```

You'll be shown a menu:

```
===== TO-DO LIST MENU =====
1. Add a task
2. View all tasks
3. Remove a task
4. Exit
============================
```

## 📸 Example Session

```
Choose an option (1-4): 1
Enter the task you want to add: Finish Python assignment
'Finish Python assignment' has been added to your list.

Choose an option (1-4): 2

--- YOUR TASKS ---
1. Finish Python assignment
------------------
```

## 🧠 Concepts Demonstrated

- `my_tasks = []` — initializing an empty list (dynamic array)
- `my_tasks.append(task)` — O(1) amortized insertion
- `for index, task in enumerate(my_tasks, start=1):` — the professional way to get both index and value
- `my_tasks.pop(index)` — removing an item by position

## 🔮 Possible Extensions

- Persist tasks to a file (JSON) so they survive program restarts
- Mark tasks as "complete" instead of deleting them
- Add due dates and sort tasks by priority

---

*Part of the DecodeLabs Industrial Training Kit — Batch 2026*
🌎 [www.decodelabs.tech](https://www.decodelabs.tech) · ✉ decodelabs.tech@gmail.com


---
[More projects](https://github.com/muhammadzaid-ses) · [LinkedIn](https://www.linkedin.com/in/muhammad-zaid-8396353a8)
