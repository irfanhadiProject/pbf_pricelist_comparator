import tkinter as tk
from tkinter import ttk

class MainWindow:
  def __init__(self, root: tk.Tk):
    self.root = root

    self.root.title("PBF Comparator")
    self.root.geometry("1100x700")
    self.root.minsize(900, 600)
    self.root.configure(bg="#F4F6FA")

    self._configure_styles()
    self._build_layout()

  def _configure_styles(self):
    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
      "Nav.TButton",
      background="#202D40",
      foreground="#CBD5E1",
      font=("Segoe UI", 10),
      padding=(12, 10),
      anchor="w",
      borderwidth=0,
    )

    style.map(
      "Nav.Tbutton",
      background=[("active", "#344A65")],
      foreground=[("active", "#FFFFFF")],
    )

  def _build_layout(self):
    container = tk.Frame(self.root, bg="#F4F6FA")
    container.pack(fill="both", expand=True)

    self.sidebar = tk.Frame(
      container,
      bg="#202D40",
      width=220,
    )

    self.sidebar.pack(side="left", fill="y")
    self.sidebar.pack_propagate(False)

    self.content = tk.Frame(
      container,
      bg="#F4F6FA",
      padx=32,
      pady=28,
    )
    self.content.pack(side="left", fill="both", expand=True)

    self._build_sidebar()
    self.show_page("Dashboard")

  def _build_sidebar(self):
    logo = tk.Label(
      self.sidebar,
      text="PBF",
      font=("Segoe UI", 24, "bold"),
      fg="#FFFFFF",
      bg="#202D40",
    )
    logo.pack(anchor="w", padx=24, pady=(28, 0))

    subtitle = tk.Label(
      self.sidebar,
      text="COMPARATOR",
      font=("Segoe UI", 9, "bold"),
      fg="#AAB9CD",
      bg="#202D40",
    )
    subtitle.pack(anchor="w", padx=25, pady=(0, 28))

    pages = [
      "Dashboard",
      "Katalog",
      "Pricelist",
      "Perbandingan",
    ]

    for page in pages:
      button = ttk.Button(
        self.sidebar,
        text=f"   {page}",
        style="Nav.TButton",
        command=lambda name=page: self.show_page(name),
      )
      button.pack(fill="x", padx=12, pady=3)

  def show_page(self, page_name: str):
    for widget in self.content.winfo_children():
      widget.destroy()

    title = tk.Label(
      self.content,
      text=page_name,
      font=("Segoe UI", 22, "bold"),
      fg="#172033",
      bg="#F4F6FA",
    )
    title.pack(anchor="w")

    if page_name == "Dashboard":
      description = "Selamat datang di PBF Comparator"
    else:
      description = f"Halaman {page_name} akan dikembangkan berikutnya"

    subtitle = tk.Label(
      self.content,
      text=description,
      font=("Segoe UI", 10),
      fg="#647488",
      bg="#F4F6FA",
    )
    subtitle.pack(anchor="w", pady=(6, 24))

    if page_name == "Dashboard":
      self._build_dashboard()

  def _build_dashboard(self):
    cards = tk.Frame(self.content, bg="#F4F6FA")
    cards.pack(fill="x")

    self._create_stat_card(cards, "Katalog Apotek", "-", 0)
    self._create_stat_card(cards, "Pricelist PBF", "-", 1)

  def _create_stat_card(self, parent, title, value, column):
    card = tk.Frame(
      parent,
      bg="#FFFFFF",
      padx=20,
      pady=18,
      highlightbackground="#E2E8F0",
      highlightthickness=1,
    )

    card.grid(
      row=0,
      column=column,
      sticky="nsew",
      padx=(0, 16),
    )

    parent.grid_columnconfigure(column, weight=1)

    tk.Label(
      card,
      text=title,
      font=("Segoe UI", 10),
      fg="#647488",
      bg="#FFFFFF"
    ).pack(anchor="w")

    tk.Label(
      card,
      text=value,
      font=("Segoe UI", 24, "bold"),
      fg="#172033",
      bg="#FFFFFF",
    ).pack(anchor="w", pady=(8, 0))
