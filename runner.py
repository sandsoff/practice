import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import importlib.util, sys, io, traceback, re, pathlib, inspect, textwrap, ast

# ── matplotlib non-blocking (optional) ─────────────────────────────
try:
    import matplotlib
    matplotlib.use("Agg")
except Exception:
    pass

SOLUTIONS = pathlib.Path(__file__).parent / "solutions.py"

# ── module loader ───────────────────────────────────────────────────
def load_module():
    spec = importlib.util.spec_from_file_location("solutions", SOLUTIONS)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

mod = load_module()

def get_funcs():
    return sorted(
        [n for n in dir(mod) if re.match(r"m\d+_s\d+_\d+_\d+", n)],
        key=lambda n: [int(x) for x in re.findall(r"\d+", n)]
    )

all_funcs = get_funcs()

# ── helpers ─────────────────────────────────────────────────────────
def run_func(name):
    fn = getattr(mod, name)
    buf = io.StringIO()
    old_out, old_err = sys.stdout, sys.stderr
    sys.stdout = sys.stderr = buf
    exc = None
    try:
        fn()
    except Exception as e:
        exc = e
        buf.write(traceback.format_exc())
    finally:
        sys.stdout, sys.stderr = old_out, old_err
    return buf.getvalue(), exc

def func_source(name):
    try:
        return inspect.getsource(getattr(mod, name))
    except Exception:
        return f"def {name}():\n    pass\n"

def label_for(name):
    m = re.match(r"m(\d+)_s(\d+)_(\d+)_(\d+)", name)
    if m:
        return f"М{m[1]} · Р{m[2]} · Т{m[3]} · З{m[4]}   {name}"
    return name

def classify_error(exc):
    if isinstance(exc, FileNotFoundError):
        return "⚠", "warn", f"Файл платформы: {exc.filename}"
    if isinstance(exc, ModuleNotFoundError):
        return "⚠", "warn", f"Модуль не установлен: {exc.name}"
    return "✗", "err", str(exc)[:120]

# ── colour palette ───────────────────────────────────────────────────
C = dict(
    bg      = "#1e1e2e",
    panel   = "#24243e",
    accent  = "#7c6af7",
    text    = "#cdd6f4",
    dim     = "#6c7086",
    green   = "#a6e3a1",
    yellow  = "#f9e2af",
    red     = "#f38ba8",
    orange  = "#fab387",
    border  = "#313244",
    code_bg = "#181825",
    dirty   = "#f9e2af",
)

# ── root ────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Практика Python")
root.geometry("1300x780")
root.configure(bg=C["bg"])

# ── top bar ─────────────────────────────────────────────────────────
bar = tk.Frame(root, bg=C["panel"], height=50)
bar.pack(fill="x")
bar.pack_propagate(False)

tk.Label(bar, text="🐍  Практика Python",
         font=("Segoe UI", 13, "bold"),
         bg=C["panel"], fg=C["accent"]).pack(side="left", padx=16)
count_var = tk.StringVar(value=f"{len(all_funcs)} заданий")
tk.Label(bar, textvariable=count_var, font=("Segoe UI", 10),
         bg=C["panel"], fg=C["dim"]).pack(side="left")

sf = tk.Frame(bar, bg=C["panel"])
sf.pack(side="right", padx=14)
tk.Label(sf, text="🔍", bg=C["panel"], fg=C["dim"],
         font=("Segoe UI", 12)).pack(side="left")
search_var = tk.StringVar()
tk.Entry(sf, textvariable=search_var, width=22,
         bg=C["border"], fg=C["text"], insertbackground=C["text"],
         relief="flat", font=("Segoe UI", 10)).pack(side="left", padx=4, ipady=4)

# ── layout ──────────────────────────────────────────────────────────
main = tk.PanedWindow(root, orient="horizontal",
                      bg=C["bg"], sashwidth=5, sashrelief="flat")
main.pack(fill="both", expand=True, padx=6, pady=6)

# ── LEFT list ───────────────────────────────────────────────────────
left = tk.Frame(main, bg=C["panel"])
main.add(left, minsize=265)

lf = tk.Frame(left, bg=C["panel"])
lf.pack(fill="both", expand=True, padx=4, pady=4)
sb_l = tk.Scrollbar(lf, bg=C["border"], troughcolor=C["bg"])
lb = tk.Listbox(lf, yscrollcommand=sb_l.set,
                bg=C["code_bg"], fg=C["text"],
                selectbackground=C["accent"], selectforeground="#fff",
                font=("Consolas", 9), relief="flat", bd=0,
                activestyle="none", highlightthickness=0)
sb_l.config(command=lb.yview)
sb_l.pack(side="right", fill="y")
lb.pack(side="left", fill="both", expand=True)

visible_funcs: list = []

def refresh_list(*_):
    q = search_var.get().lower()
    visible_funcs.clear()
    visible_funcs.extend(f for f in all_funcs if q in f.lower())
    lb.delete(0, "end")
    for f in visible_funcs:
        lb.insert("end", "  " + label_for(f))

search_var.trace_add("write", refresh_list)
refresh_list()

# ── RIGHT ───────────────────────────────────────────────────────────
right = tk.Frame(main, bg=C["panel"])
main.add(right, minsize=800)

title_var = tk.StringVar(value="Выберите задание")
tk.Label(right, textvariable=title_var,
         bg=C["panel"], fg=C["accent"],
         font=("Segoe UI", 11, "bold"), anchor="w"
         ).pack(fill="x", padx=12, pady=(8, 2))

# notebook
nb = ttk.Notebook(right)
nb.pack(fill="both", expand=True, padx=6, pady=(0, 4))

style = ttk.Style()
style.theme_use("default")
style.configure("TNotebook",     background=C["bg"], borderwidth=0)
style.configure("TNotebook.Tab", background=C["border"], foreground=C["dim"],
                font=("Segoe UI", 10), padding=[12, 5])
style.map("TNotebook.Tab",
          background=[("selected", C["accent"])],
          foreground=[("selected", "#fff")])

# ══════════════════════════════════════════════════════
# TAB 1 — РЕДАКТОР КОДА
# ══════════════════════════════════════════════════════
tab_code = tk.Frame(nb, bg=C["code_bg"])
nb.add(tab_code, text="  ✏️  Редактор  ")

# editor toolbar
etb = tk.Frame(tab_code, bg=C["panel"])
etb.pack(fill="x")

dirty_var  = tk.StringVar(value="")   # "● изменено" when dirty
saved_var  = tk.StringVar(value="")
cur_name   = [None]                   # currently displayed function

def ebtn(text, cmd, color=None, side="left"):
    b = tk.Button(etb, text=text, command=cmd,
                  bg=color or C["accent"], fg="#fff",
                  font=("Segoe UI", 9, "bold"),
                  relief="flat", bd=0, padx=10, pady=4,
                  activebackground=C["border"], cursor="hand2")
    b.pack(side=side, padx=3, pady=4)
    return b

ebtn("💾  Сохранить", lambda: do_save(), color="#1e8a6e")
ebtn("▶  Сохранить и запустить", lambda: (do_save(), do_run()), color=C["accent"])
ebtn("↺  Сбросить", lambda: do_reset())

tk.Label(etb, textvariable=dirty_var, bg=C["panel"],
         fg=C["yellow"], font=("Segoe UI", 9)).pack(side="left", padx=6)
tk.Label(etb, textvariable=saved_var, bg=C["panel"],
         fg=C["green"],  font=("Segoe UI", 9)).pack(side="left")

# line-number canvas + editor side by side
editor_frame = tk.Frame(tab_code, bg=C["code_bg"])
editor_frame.pack(fill="both", expand=True)

line_canvas = tk.Canvas(editor_frame, width=40, bg="#11111b",
                        highlightthickness=0)
line_canvas.pack(side="left", fill="y")

editor_scroll = tk.Scrollbar(editor_frame, orient="vertical")
editor_scroll.pack(side="right", fill="y")

hscroll = tk.Scrollbar(tab_code, orient="horizontal")
hscroll.pack(fill="x")

editor = tk.Text(editor_frame,
                 wrap="none",
                 bg=C["code_bg"], fg=C["text"],
                 font=("Consolas", 11),
                 insertbackground=C["text"],
                 selectbackground=C["accent"],
                 relief="flat", bd=0,
                 undo=True, maxundo=50,
                 yscrollcommand=editor_scroll.set,
                 xscrollcommand=hscroll.set,
                 tabs="4c")
editor.pack(side="left", fill="both", expand=True, padx=(4, 0), pady=4)
editor_scroll.config(command=editor.yview)
hscroll.config(command=editor.xview)

# syntax tags
editor.tag_config("kw",      foreground="#cba6f7")
editor.tag_config("builtin", foreground="#89b4fa")
editor.tag_config("string",  foreground="#a6e3a1")
editor.tag_config("comment", foreground="#6c7086")
editor.tag_config("number",  foreground="#fab387")
editor.tag_config("defname", foreground="#f9e2af")
editor.tag_config("error_line", background="#3b1a1a")

KW_PAT = [
    (r"'[^'\n]*'|\"[^'\n]*\"",                                                     "string"),
    (r"#[^\n]*",                                                                     "comment"),
    (r"\b(def|return|if|elif|else|for|while|in|not|and|or|import|from|as|class|"
     r"pass|break|continue|True|False|None|lambda|with|try|except|finally|"
     r"yield|global|nonlocal)\b",                                                   "kw"),
    (r"\b(print|len|range|sum|max|min|abs|int|float|str|bool|list|dict|zip|"
     r"enumerate|sorted|reversed|round|type|isinstance|append|extend|pop|"
     r"format|replace|find|split|join|strip|lower|upper)\b",                       "builtin"),
    (r"\b\d+\.?\d*\b",                                                              "number"),
]

def rehighlight(event=None):
    src = editor.get("1.0", "end-1c")
    for tag in ("kw", "builtin", "string", "comment", "number", "defname"):
        editor.tag_remove(tag, "1.0", "end")
    for pat, tag in KW_PAT:
        for m in re.finditer(pat, src, re.MULTILINE):
            editor.tag_add(tag, f"1.0+{m.start()}c", f"1.0+{m.end()}c")
    for m in re.finditer(r"\bdef\s+(\w+)", src):
        editor.tag_add("defname", f"1.0+{m.start(1)}c", f"1.0+{m.end(1)}c")
    update_lines()

def update_lines(event=None):
    line_canvas.delete("all")
    i = editor.index("@0,0")
    while True:
        dline = editor.dlineinfo(i)
        if dline is None:
            break
        y = dline[1]
        linenum = i.split(".")[0]
        line_canvas.create_text(36, y + 8, anchor="e",
                                text=linenum, fill="#4a4a6a",
                                font=("Consolas", 10))
        next_i = editor.index(f"{i}+1line")
        if next_i == i:
            break
        i = next_i

def mark_dirty(event=None):
    dirty_var.set("● изменено")
    saved_var.set("")

editor.bind("<KeyRelease>", lambda e: (rehighlight(), mark_dirty()))
editor.bind("<MouseWheel>", update_lines)
editor_scroll.config(command=lambda *a: (editor.yview(*a), update_lines()))

def load_into_editor(name):
    cur_name[0] = name
    src = func_source(name)
    editor.delete("1.0", "end")
    editor.insert("1.0", src)
    editor.edit_reset()
    rehighlight()
    dirty_var.set("")
    saved_var.set("")

def do_save():
    name = cur_name[0]
    if not name:
        return
    new_src = editor.get("1.0", "end-1c")
    # validate syntax first
    try:
        ast.parse(new_src)
    except SyntaxError as e:
        messagebox.showerror("Синтаксическая ошибка",
                             f"Строка {e.lineno}: {e.msg}\n\n{e.text}")
        # highlight error line
        editor.tag_remove("error_line", "1.0", "end")
        editor.tag_add("error_line", f"{e.lineno}.0", f"{e.lineno}.end")
        return
    editor.tag_remove("error_line", "1.0", "end")
    # replace function in solutions.py
    full = SOLUTIONS.read_text(encoding="utf-8")
    old_src = func_source(name)
    if old_src in full:
        full = full.replace(old_src, new_src, 1)
    else:
        # fallback: append / warn
        messagebox.showwarning("Предупреждение",
                               "Не удалось найти оригинал функции.\n"
                               "Изменения добавлены в конец файла.")
        full = full.rstrip() + "\n\n" + new_src + "\n"
    SOLUTIONS.write_text(full, encoding="utf-8")
    # reload module
    global mod
    mod = load_module()
    dirty_var.set("")
    saved_var.set("✓ сохранено")
    title_var.set(f"✓  {name}  — сохранено")

def do_reset():
    name = cur_name[0]
    if name:
        load_into_editor(name)
        dirty_var.set("")
        saved_var.set("")

# ══════════════════════════════════════════════════════
# TAB 2 — ВЫВОД
# ══════════════════════════════════════════════════════
tab_out = tk.Frame(nb, bg=C["bg"])
nb.add(tab_out, text="  ▶  Вывод  ")

btn_row = tk.Frame(tab_out, bg=C["bg"])
btn_row.pack(fill="x", padx=6, pady=4)

def obtn(text, cmd, color=None):
    b = tk.Button(btn_row, text=text, command=cmd,
                  bg=color or C["accent"], fg="#fff",
                  font=("Segoe UI", 10, "bold"),
                  relief="flat", bd=0, padx=14, pady=5,
                  activebackground=C["border"], cursor="hand2")
    b.pack(side="left", padx=3)
    return b

result_var = tk.StringVar(value="")
tk.Label(btn_row, textvariable=result_var, bg=C["bg"],
         fg=C["dim"], font=("Segoe UI", 9)).pack(side="right", padx=8)

output_box = scrolledtext.ScrolledText(
    tab_out, wrap="word", state="disabled",
    bg=C["code_bg"], fg=C["text"],
    font=("Consolas", 11), relief="flat", bd=0,
    selectbackground=C["accent"])
output_box.pack(fill="both", expand=True, padx=6, pady=(0, 6))
output_box.tag_config("ok",   foreground=C["green"])
output_box.tag_config("warn", foreground=C["yellow"])
output_box.tag_config("err",  foreground=C["red"])
output_box.tag_config("dim",  foreground=C["dim"])

def write_out(text, tag=None):
    output_box.config(state="normal")
    output_box.insert("end", text, (tag,) if tag else ())
    output_box.config(state="disabled")

def clear_out():
    output_box.config(state="normal")
    output_box.delete("1.0", "end")
    output_box.config(state="disabled")

def do_run():
    sel = lb.curselection()
    if not sel:
        return
    name = visible_funcs[sel[0]]
    title_var.set(f"▶  {name}")
    nb.select(tab_out)
    clear_out()
    result, exc = run_func(name)
    if exc:
        sym, tag, msg = classify_error(exc)
        write_out(f"{sym} {name}\n   {msg}\n", tag)
        if tag == "err":
            write_out("\n" + result, "err")
        result_var.set(f"{sym} ошибка")
    elif result.strip():
        write_out(result)
        result_var.set("✓ ОК")
    else:
        write_out("(нет вывода — задание без print)\n", "dim")
        result_var.set("✓ ОК (без вывода)")

def do_run_all():
    nb.select(tab_out)
    clear_out()
    title_var.set("⚙  Запуск всех...")
    root.update()
    ok = warn = err = 0
    for name in visible_funcs:
        result, exc = run_func(name)
        if exc:
            sym, tag, msg = classify_error(exc)
            write_out(f"{sym} {name} — {msg}\n", tag)
            warn += (tag == "warn")
            err  += (tag == "err")
        else:
            write_out(f"✓ {name}\n", "ok")
            ok += 1
    write_out(f"\n── {ok} ОК", "dim")
    if warn: write_out(f"  ⚠ {warn} платформа", "warn")
    if err:  write_out(f"  ✗ {err} ошибок", "err")
    write_out("\n", "dim")
    title_var.set(f"Готово: {ok} ОК / ⚠{warn} / ✗{err}")

obtn("▶  Запустить", do_run)
obtn("⚡  Все задания", do_run_all, color="#1e8a6e")
obtn("✕  Очистить", lambda: (clear_out(), result_var.set("")), color=C["dim"])

# ── list selection ───────────────────────────────────────────────────
def on_select(event=None):
    sel = lb.curselection()
    if not sel:
        return
    name = visible_funcs[sel[0]]
    title_var.set(name)
    load_into_editor(name)
    nb.select(tab_code)
    result_var.set("")

def on_double(event=None):
    on_select()
    do_run()
    nb.select(tab_out)

lb.bind("<<ListboxSelect>>", on_select)
lb.bind("<Double-Button-1>",  on_double)
lb.bind("<Return>",           lambda e: (do_run(), nb.select(tab_out)))

# Ctrl+S to save from editor
root.bind_all("<Control-s>", lambda e: do_save())

# ── status bar ──────────────────────────────────────────────────────
tk.Label(root,
         text="Клик — открыть код   │   Двойной клик / Enter — запустить"
              "   │   Ctrl+S — сохранить   │   ⚠ = файл только на сервере",
         bg=C["border"], fg=C["dim"], font=("Segoe UI", 8), anchor="w"
         ).pack(fill="x", side="bottom", ipady=3, padx=4)

root.mainloop()
