import json
import csv
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

APP_TITLE = "TaskFlow - Gerenciador de Tarefas"
DATA_FILE = Path("tasks.json")

tasks = []
selected_task_id = None


def generate_id():
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def load_tasks():
    global tasks
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                tasks = json.load(file)
        except (json.JSONDecodeError, OSError):
            tasks = []
    else:
        tasks = []


def save_tasks():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def clear_form():
    global selected_task_id
    selected_task_id = None
    entry_title.delete(0, tk.END)
    text_description.delete("1.0", tk.END)
    combo_priority.set("Média")
    combo_status.set("Pendente")
    entry_search.delete(0, tk.END)
    filter_status.set("Todos")
    update_status_bar("Formulário limpo.")


def update_status_bar(message="Pronto."):
    total = len(tasks)
    done = sum(1 for task in tasks if task["status"] == "Concluída")
    pending = total - done
    status_var.set(f"{message} | Total: {total} | Pendentes: {pending} | Concluídas: {done}")


def refresh_table(filtered_tasks=None):
    for item in tree.get_children():
        tree.delete(item)

    dataset = filtered_tasks if filtered_tasks is not None else tasks

    for task in dataset:
        tree.insert(
            "",
            tk.END,
            iid=str(task["id"]),
            values=(task["id"], task["title"], task["priority"], task["status"])
        )

    update_status_bar()


def validate_form():
    title = entry_title.get().strip()
    description = text_description.get("1.0", tk.END).strip()

    if not title:
        messagebox.showwarning("Campo obrigatório", "Informe um título para a tarefa.")
        return None

    return {
        "title": title,
        "description": description,
        "priority": combo_priority.get(),
        "status": combo_status.get()
    }


def add_task():
    data = validate_form()
    if not data:
        return

    new_task = {
        "id": generate_id(),
        **data
    }
    tasks.append(new_task)
    save_tasks()
    refresh_table()
    clear_form()
    update_status_bar("Tarefa adicionada com sucesso.")


def update_task():
    global selected_task_id
    if selected_task_id is None:
        messagebox.showinfo("Seleção necessária", "Selecione uma tarefa para editar.")
        return

    data = validate_form()
    if not data:
        return

    for task in tasks:
        if task["id"] == selected_task_id:
            task.update(data)
            break

    save_tasks()
    refresh_table()
    clear_form()
    update_status_bar("Tarefa atualizada com sucesso.")


def delete_task():
    global selected_task_id
    if selected_task_id is None:
        messagebox.showinfo("Seleção necessária", "Selecione uma tarefa para excluir.")
        return

    confirm = messagebox.askyesno(
        "Confirmar exclusão",
        "Deseja realmente excluir a tarefa selecionada?"
    )
    if not confirm:
        return

    remaining = [task for task in tasks if task["id"] != selected_task_id]
    tasks.clear()
    tasks.extend(remaining)
    save_tasks()
    refresh_table()
    clear_form()
    update_status_bar("Tarefa excluída com sucesso.")


def on_select_task(event=None):
    global selected_task_id
    selected = tree.selection()

    if not selected:
        return

    item_id = int(selected[0])
    task = next((task for task in tasks if task["id"] == item_id), None)

    if not task:
        return

    selected_task_id = task["id"]

    entry_title.delete(0, tk.END)
    entry_title.insert(0, task["title"])

    text_description.delete("1.0", tk.END)
    text_description.insert("1.0", task["description"])

    combo_priority.set(task["priority"])
    combo_status.set(task["status"])

    update_status_bar(f"Tarefa {task['id']} selecionada.")


def search_and_filter():
    search_term = entry_search.get().strip().lower()
    selected_filter = filter_status.get()

    filtered = []
    for task in tasks:
        matches_text = (
            search_term in task["title"].lower()
            or search_term in task["description"].lower()
        )
        matches_status = selected_filter == "Todos" or task["status"] == selected_filter

        if matches_text and matches_status:
            filtered.append(task)

    refresh_table(filtered)
    update_status_bar("Filtro aplicado.")


def mark_as_done():
    global selected_task_id
    if selected_task_id is None:
        messagebox.showinfo("Seleção necessária", "Selecione uma tarefa para concluir.")
        return

    for task in tasks:
        if task["id"] == selected_task_id:
            task["status"] = "Concluída"
            break

    save_tasks()
    refresh_table()
    clear_form()
    update_status_bar("Tarefa marcada como concluída.")


def export_csv():
    if not tasks:
        messagebox.showinfo("Sem dados", "Não há tarefas para exportar.")
        return

    file_path = filedialog.asksaveasfilename(
        title="Exportar tarefas",
        defaultextension=".csv",
        filetypes=[("Arquivo CSV", "*.csv")]
    )

    if not file_path:
        return

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Título", "Descrição", "Prioridade", "Status"])
        for task in tasks:
            writer.writerow([
                task["id"],
                task["title"],
                task["description"],
                task["priority"],
                task["status"]
            ])

    update_status_bar("Exportação CSV concluída.")
    messagebox.showinfo("Sucesso", "Arquivo CSV exportado com sucesso.")


def build_interface():
    global root
    global entry_title, text_description
    global combo_priority, combo_status
    global tree, status_var
    global entry_search, filter_status

    root = tk.Tk()
    root.title(APP_TITLE)
    root.geometry("980x650")
    root.minsize(900, 580)

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", rowheight=28)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
    style.configure("TButton", padding=8)
    style.configure("TLabel", font=("Segoe UI", 10))
    style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"))

    main_frame = ttk.Frame(root, padding=16)
    main_frame.pack(fill="both", expand=True)

    header = ttk.Label(main_frame, text="TaskFlow - Gerenciador de Tarefas", style="Header.TLabel")
    header.grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 12))

    ttk.Label(main_frame, text="Título").grid(row=1, column=0, sticky="w")
    entry_title = ttk.Entry(main_frame, width=45)
    entry_title.grid(row=2, column=0, columnspan=2, sticky="ew", padx=(0, 8), pady=(0, 10))

    ttk.Label(main_frame, text="Prioridade").grid(row=1, column=2, sticky="w")
    combo_priority = ttk.Combobox(
        main_frame,
        values=["Baixa", "Média", "Alta"],
        state="readonly",
        width=15
    )
    combo_priority.grid(row=2, column=2, sticky="ew", padx=(0, 8), pady=(0, 10))
    combo_priority.set("Média")

    ttk.Label(main_frame, text="Status").grid(row=1, column=3, sticky="w")
    combo_status = ttk.Combobox(
        main_frame,
        values=["Pendente", "Em andamento", "Concluída"],
        state="readonly",
        width=18
    )
    combo_status.grid(row=2, column=3, sticky="ew", pady=(0, 10))
    combo_status.set("Pendente")

    ttk.Label(main_frame, text="Descrição").grid(row=3, column=0, sticky="w")
    text_description = tk.Text(main_frame, height=6, wrap="word", font=("Segoe UI", 10))
    text_description.grid(row=4, column=0, columnspan=4, sticky="nsew", pady=(0, 10))

    button_frame = ttk.Frame(main_frame)
    button_frame.grid(row=5, column=0, columnspan=4, sticky="ew", pady=(0, 14))

    ttk.Button(button_frame, text="Adicionar", command=add_task).pack(side="left", padx=(0, 8))
    ttk.Button(button_frame, text="Atualizar", command=update_task).pack(side="left", padx=(0, 8))
    ttk.Button(button_frame, text="Excluir", command=delete_task).pack(side="left", padx=(0, 8))
    ttk.Button(button_frame, text="Concluir", command=mark_as_done).pack(side="left", padx=(0, 8))
    ttk.Button(button_frame, text="Limpar", command=clear_form).pack(side="left", padx=(0, 8))
    ttk.Button(button_frame, text="Exportar CSV", command=export_csv).pack(side="right")

    filter_box = ttk.LabelFrame(main_frame, text="Busca e filtros", padding=10)
    filter_box.grid(row=6, column=0, columnspan=4, sticky="ew", pady=(0, 12))

    ttk.Label(filter_box, text="Buscar").grid(row=0, column=0, sticky="w")
    entry_search = ttk.Entry(filter_box, width=40)
    entry_search.grid(row=1, column=0, sticky="ew", padx=(0, 10))

    ttk.Label(filter_box, text="Filtrar por status").grid(row=0, column=1, sticky="w")
    filter_status = ttk.Combobox(
        filter_box,
        values=["Todos", "Pendente", "Em andamento", "Concluída"],
        state="readonly",
        width=20
    )
    filter_status.grid(row=1, column=1, sticky="ew", padx=(0, 10))
    filter_status.set("Todos")

    ttk.Button(filter_box, text="Aplicar filtro", command=search_and_filter).grid(row=1, column=2, sticky="ew")
    filter_box.columnconfigure(0, weight=1)
    filter_box.columnconfigure(1, weight=1)

    columns = ("id", "title", "priority", "status")
    tree = ttk.Treeview(main_frame, columns=columns, show="headings")
    tree.heading("id", text="ID")
    tree.heading("title", text="Título")
    tree.heading("priority", text="Prioridade")
    tree.heading("status", text="Status")

    tree.column("id", width=70, anchor="center")
    tree.column("title", width=450)
    tree.column("priority", width=120, anchor="center")
    tree.column("status", width=150, anchor="center")

    tree.grid(row=7, column=0, columnspan=4, sticky="nsew")

    scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.grid(row=7, column=4, sticky="ns")

    tree.bind("<<TreeviewSelect>>", on_select_task)

    status_var = tk.StringVar(value="Pronto.")
    status_label = ttk.Label(root, textvariable=status_var, relief="sunken", anchor="w", padding=8)
    status_label.pack(fill="x", side="bottom")

    main_frame.columnconfigure(0, weight=2)
    main_frame.columnconfigure(1, weight=2)
    main_frame.columnconfigure(2, weight=1)
    main_frame.columnconfigure(3, weight=1)
    main_frame.rowconfigure(4, weight=1)
    main_frame.rowconfigure(7, weight=3)

    load_tasks()
    refresh_table()

    root.mainloop()


if __name__ == "__main__":
    build_interface()
