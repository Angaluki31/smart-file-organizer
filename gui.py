
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import shutil

from organizer import get_category, get_unique_destination


class SmartFileOrganizerGUI:

    def __init__(self, root):
        self.root = root

        self.root.title("Smart File Organizer")
        self.root.geometry("1050x700")
        self.root.minsize(850, 550)

        self.selected_folder = None
        self.files_to_organize = []
        self.all_preview_rows = []

        self.setup_style()
        self.create_widgets()

    # -----------------------------
    # GUI STYLING
    # -----------------------------

    def setup_style(self):
        self.root.configure(bg="#111827")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TFrame",
            background="#111827"
        )

        style.configure(
            "TLabel",
            background="#111827",
            foreground="#F9FAFB",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Title.TLabel",
            font=("Segoe UI", 24, "bold"),
            foreground="#60A5FA"
        )

        style.configure(
            "Card.TFrame",
            background="#1F2937"
        )

        style.configure(
            "CardTitle.TLabel",
            background="#1F2937",
            foreground="#9CA3AF",
            font=("Segoe UI", 10)
        )

        style.configure(
            "CardValue.TLabel",
            background="#1F2937",
            foreground="#FFFFFF",
            font=("Segoe UI", 22, "bold")
        )

        style.configure(
            "Treeview",
            background="#1F2937",
            foreground="#F9FAFB",
            fieldbackground="#1F2937",
            rowheight=30,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#374151",
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "#FFFFFF")]
        )

        style.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=8
        )

        style.configure(
            "Horizontal.TProgressbar",
            troughcolor="#374151",
            background="#3B82F6"
        )

    # -----------------------------
    # CREATE GUI
    # -----------------------------

    def create_widgets(self):

        # Header
        header = ttk.Frame(self.root)
        header.pack(fill="x", padx=25, pady=20)

        title = ttk.Label(
            header,
            text="Smart File Organizer",
            style="Title.TLabel"
        )
        title.pack(anchor="w")

        subtitle = ttk.Label(
            header,
            text="Organize your files with ease"
        )
        subtitle.pack(anchor="w", pady=5)

        # Dashboard cards
        dashboard = ttk.Frame(self.root)
        dashboard.pack(fill="x", padx=25, pady=10)

        self.total_label = self.create_card(
            dashboard,
            "Total Files",
            "0"
        )

        self.category_label = self.create_card(
            dashboard,
            "Categories",
            "0"
        )

        self.ready_label = self.create_card(
            dashboard,
            "Ready to Organize",
            "0"
        )

        # Folder selection
        folder_frame = ttk.Frame(self.root)
        folder_frame.pack(fill="x", padx=25, pady=10)

        self.folder_label = ttk.Label(
            folder_frame,
            text="No folder selected",
            wraplength=700
        )
        self.folder_label.pack(side="left")

        ttk.Button(
            folder_frame,
            text="Choose Folder",
            command=self.choose_folder
        ).pack(side="right")

        # Search bar
        search_frame = ttk.Frame(self.root)
        search_frame.pack(fill="x", padx=25, pady=5)

        ttk.Label(
            search_frame,
            text="Search files:"
        ).pack(side="left", padx=5)

        self.search_var = tk.StringVar()

        self.search_var.trace_add(
            "write",
            self.filter_files
        )

        self.search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            width=35
        )
        self.search_entry.pack(side="left", padx=5)

        # File table
        table_frame = ttk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        columns = (
            "filename",
            "category",
            "destination"
        )

        self.file_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.file_table.heading(
            "filename",
            text="File Name"
        )

        self.file_table.heading(
            "category",
            text="Category"
        )

        self.file_table.heading(
            "destination",
            text="Destination"
        )

        self.file_table.column(
            "filename",
            width=350
        )

        self.file_table.column(
            "category",
            width=180
        )

        self.file_table.column(
            "destination",
            width=300
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.file_table.yview
        )

        self.file_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.file_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Progress bar
        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            mode="determinate"
        )

        self.progress.pack(
            fill="x",
            padx=25,
            pady=5
        )

        # Action buttons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=15)

        ttk.Button(
            button_frame,
            text="Preview Files",
            command=self.preview_files
        ).pack(side="left", padx=8)

        ttk.Button(
            button_frame,
            text="Organize Files",
            command=self.organize_files
        ).pack(side="left", padx=8)

        ttk.Button(
            button_frame,
            text="Clear Search",
            command=self.clear_search
        ).pack(side="left", padx=8)

        # Status bar
        self.status_label = ttk.Label(
            self.root,
            text="Ready",
            foreground="#60A5FA"
        )

        self.status_label.pack(
            anchor="w",
            padx=25,
            pady=10
        )

    # -----------------------------
    # DASHBOARD CARDS
    # -----------------------------

    def create_card(self, parent, title, value):

        card = ttk.Frame(
            parent,
            style="Card.TFrame",
            padding=15
        )

        card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=8
        )

        ttk.Label(
            card,
            text=title,
            style="CardTitle.TLabel"
        ).pack(anchor="w")

        value_label = ttk.Label(
            card,
            text=value,
            style="CardValue.TLabel"
        )

        value_label.pack(anchor="w", pady=5)

        return value_label

    # -----------------------------
    # SELECT FOLDER
    # -----------------------------

    def choose_folder(self):

        folder = filedialog.askdirectory(
            title="Select a folder"
        )

        if folder:
            self.selected_folder = Path(folder)

            self.folder_label.config(
                text=str(self.selected_folder)
            )

            self.files_to_organize = []
            self.all_preview_rows = []

            self.file_table.delete(
                *self.file_table.get_children()
            )

            self.update_dashboard(0, 0, 0)

            self.status_label.config(
                text="Folder selected. Preview files."
            )

    # -----------------------------
    # PREVIEW FILES
    # -----------------------------

    def preview_files(self):

        if self.selected_folder is None:
            messagebox.showwarning(
                "No Folder",
                "Please select a folder first."
            )
            return

        self.file_table.delete(
            *self.file_table.get_children()
        )

        self.files_to_organize = []
        self.all_preview_rows = []

        category_counts = {}

        for file_path in self.selected_folder.iterdir():

            if not file_path.is_file():
                continue

            category = get_category(file_path)

            destination_folder = (
                self.selected_folder / category
            )

            # Skip files already organized
            if file_path.parent == destination_folder:
                continue

            destination = get_unique_destination(
                destination_folder / file_path.name
            )

            self.files_to_organize.append(
                (file_path, destination, category)
            )

            row = (
                file_path.name,
                category,
                destination.name
            )

            self.all_preview_rows.append(row)

            category_counts[category] = (
                category_counts.get(category, 0) + 1
            )

        self.update_dashboard(
            len(self.all_preview_rows),
            len(category_counts),
            len(self.files_to_organize)
        )

        self.display_rows(self.all_preview_rows)

        self.status_label.config(
            text="Preview completed successfully."
        )

    # -----------------------------
    # DISPLAY TABLE ROWS
    # -----------------------------

    def display_rows(self, rows):

        self.file_table.delete(
            *self.file_table.get_children()
        )

        for row in rows:
            self.file_table.insert(
                "",
                "end",
                values=row
            )

    # -----------------------------
    # SEARCH / FILTER
    # -----------------------------

    def filter_files(self, *args):

        search_text = self.search_var.get().lower()

        filtered_rows = [
            row for row in self.all_preview_rows
            if search_text in row[0].lower()
            or search_text in row[1].lower()
        ]

        self.display_rows(filtered_rows)

    def clear_search(self):

        self.search_var.set("")

    # -----------------------------
    # UPDATE DASHBOARD
    # -----------------------------

    def update_dashboard(
        self,
        total_files,
        categories,
        ready_files
    ):

        self.total_label.config(
            text=str(total_files)
        )

        self.category_label.config(
            text=str(categories)
        )

        self.ready_label.config(
            text=str(ready_files)
        )

    # -----------------------------
    # ORGANIZE FILES
    # -----------------------------

    def organize_files(self):

        if not self.files_to_organize:
            messagebox.showwarning(
                "No Files",
                "Please preview files first."
            )
            return

        confirmation = messagebox.askyesno(
            "Confirm Organization",
            "Do you want to organize these files?"
        )

        if not confirmation:
            return

        total = len(self.files_to_organize)
        moved_count = 0
        failed_count = 0

        self.progress["maximum"] = total
        self.progress["value"] = 0

        for index, item in enumerate(
            self.files_to_organize,
            start=1
        ):

            file_path, destination, category = item

            try:
                destination.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                shutil.move(
                    str(file_path),
                    str(destination)
                )

                moved_count += 1

            except OSError as error:

                failed_count += 1

                print(
                    f"Could not move {file_path.name}: {error}"
                )

            self.progress["value"] = index

            self.status_label.config(
                text=f"Processing {index} of {total} files..."
            )

            self.root.update_idletasks()

        self.files_to_organize = []

        self.preview_files()

        self.status_label.config(
            text=f"Finished! Moved: {moved_count}, Failed: {failed_count}"
        )

        messagebox.showinfo(
            "Organization Complete",
            f"Files moved: {moved_count}\n"
            f"Files failed: {failed_count}"
        )


if __name__ == "__main__":

    root = tk.Tk()

    app = SmartFileOrganizerGUI(root)

    root.mainloop()
