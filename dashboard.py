import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import MaxNLocator

from algorithms.fcfs import fcfs
from algorithms.sjf import sjf
from algorithms.priority import priority_scheduling
from algorithms.round_robin import round_robin


class CPUSchedulingDashboard:

    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduling Visualizer")
        self.root.geometry("1100x750")
        self.root.configure(bg="#111c2f")

        self.processes = []

        self.setup_styles()
        self.create_dashboard()

    # ---------------- STYLES ----------------

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        self.bg = "#0b1220"
        self.panel = "#111c2f"
        self.panel_alt = "#17243a"
        self.text = "#e5edf8"
        self.muted = "#91a4bd"
        self.accent = "#6366f1"
        self.cyan = "#22d3ee"
        self.green = "#10b981"
        self.red = "#f87171"

        style.configure(
            "Treeview",
            background=self.panel_alt,
            foreground=self.text,
            fieldbackground=self.panel_alt,
            rowheight=34,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#24344d",
            foreground="#eaf2ff",
            relief="flat",
            borderwidth=0,
            font=("Segoe UI", 10, "bold"),
            padding=(8, 10)
        )

        style.map(
            "Treeview",
            background=[("selected", "#344a70")],
            foreground=[("selected", "#ffffff")]
        )

        style.configure(
            "TCombobox",
            fieldbackground="#1c2b42",
            background="#263956",
            foreground="#e5edf8",
            arrowcolor="#22d3ee",
            padding=8
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", "#1c2b42")],
            foreground=[("readonly", "#e5edf8")]
        )

    def make_button(self, parent, text, command, color=None, width=None):

        color = color or self.accent

        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground="#4f46e5",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            padx=16,
            pady=10,
            width=width
        )

        return button

    def make_section(self, parent, title):

        frame = tk.LabelFrame(
            parent,
            text="  " + title + "  ",
            font=("Segoe UI", 11, "bold"),
            bg=self.panel,
            fg=self.cyan,
            bd=1,
            relief="solid",
            highlightthickness=0,
            padx=16,
            pady=14,
            labelanchor="nw"
        )

        return frame

    # ---------------- MAIN DASHBOARD ----------------

    def create_dashboard(self):

        self.root.configure(bg=self.bg)
        self.root.geometry("1250x900")
        self.root.minsize(1050, 760)

        # Scrollable workspace

        outer = tk.Frame(self.root, bg=self.bg)
        outer.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            outer,
            bg=self.bg,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            outer,
            orient="vertical",
            command=canvas.yview
        )

        content = tk.Frame(canvas, bg=self.bg)

        content.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                canvas_window,
                width=event.width
            )
        )

        def on_mousewheel(event):
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        canvas.bind_all("<MouseWheel>", on_mousewheel)

        # Header

        header = tk.Frame(
            content,
            bg="#111c2f",
            padx=28,
            pady=22
        )

        header.pack(
            fill="x",
            padx=22,
            pady=(20, 14)
        )

        brand = tk.Frame(
            header,
            bg="#111c2f"
        )

        brand.pack(side="left", fill="y")

        tk.Label(
            brand,
            text="CPU SCHEDULING",
            font=("Segoe UI", 21, "bold"),
            bg="#111c2f",
            fg="#f8fafc"
        ).pack(anchor="w")

        tk.Label(
            brand,
            text="VISUALIZER  /  PERFORMANCE ANALYTICS",
            font=("Segoe UI", 9, "bold"),
            bg="#111c2f",
            fg="#22d3ee"
        ).pack(anchor="w", pady=(4, 0))

        tk.Label(
            header,
            text="●  READY",
            font=("Segoe UI", 10, "bold"),
            bg="#12352f",
            fg="#34d399",
            padx=13,
            pady=8
        ).pack(side="right", anchor="center")

        tk.Label(
            content,
            text="Manage processes, run scheduling simulations and compare algorithm performance.",
            font=("Segoe UI", 10),
            bg=self.bg,
            fg=self.muted
        ).pack(
            anchor="w",
            padx=28,
            pady=(0, 12)
        )

        # PROCESS INPUT

        input_frame = self.make_section(
            content,
            "PROCESS DETAILS"
        )

        input_frame.pack(
            fill="x",
            padx=22,
            pady=9
        )

        fields = [
            ("Process ID", 0),
            ("Arrival Time", 1),
            ("Burst Time", 2),
            ("Priority", 3)
        ]

        for label, column in fields:

            tk.Label(
                input_frame,
                text=label,
                font=("Segoe UI", 9, "bold"),
                bg=self.panel,
                fg=self.muted
            ).grid(
                row=0,
                column=column,
                padx=9,
                pady=(2, 8),
                sticky="w"
            )

        entry_style = {
            "width": 16,
            "font": ("Segoe UI", 10),
            "bg": "#1c2b42",
            "fg": "#f8fafc",
            "insertbackground": "#ffffff",
            "relief": "flat",
            "bd": 0,
            "highlightthickness": 1,
            "highlightbackground": "#30435f",
            "highlightcolor": "#6366f1"
        }

        self.pid_entry = tk.Entry(
            input_frame,
            **entry_style
        )

        self.arrival_entry = tk.Entry(
            input_frame,
            **entry_style
        )

        self.burst_entry = tk.Entry(
            input_frame,
            **entry_style
        )

        self.priority_entry = tk.Entry(
            input_frame,
            **entry_style
        )

        self.pid_entry.grid(
            row=1, column=0,
            padx=9, pady=3,
            ipady=8, sticky="ew"
        )

        self.arrival_entry.grid(
            row=1, column=1,
            padx=9, pady=3,
            ipady=8, sticky="ew"
        )

        self.burst_entry.grid(
            row=1, column=2,
            padx=9, pady=3,
            ipady=8, sticky="ew"
        )

        self.priority_entry.grid(
            row=1, column=3,
            padx=9, pady=3,
            ipady=8, sticky="ew"
        )

        self.make_button(
            input_frame,
            "＋  Add Process",
            self.add_process,
            self.accent,
            16
        ).grid(
            row=1,
            column=4,
            padx=(14, 4),
            pady=3
        )

        for column in range(4):
            input_frame.grid_columnconfigure(
                column,
                weight=1
            )

        # PROCESS TABLE

        table_frame = self.make_section(
            content,
            "PROCESS QUEUE"
        )

        table_frame.pack(
            fill="x",
            padx=22,
            pady=9
        )

        columns = (
            "PID",
            "Arrival",
            "Burst",
            "Priority"
        )

        self.process_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=4
        )

        for column in columns:

            self.process_table.heading(
                column,
                text=column.upper()
            )

            self.process_table.column(
                column,
                width=150,
                anchor="center"
            )

        self.process_table.pack(
            fill="x",
            pady=(2, 12)
        )

        action_row = tk.Frame(
            table_frame,
            bg=self.panel
        )

        action_row.pack(fill="x")

        self.make_button(
            action_row,
            "Delete Selected",
            self.delete_process,
            "#b45353",
            16
        ).pack(
            side="left",
            padx=(0, 8)
        )

        self.make_button(
            action_row,
            "Clear All",
            self.clear_processes,
            "#475569",
            12
        ).pack(side="left")

        # SIMULATION CONTROLS

        control_frame = self.make_section(
            content,
            "SIMULATION CONTROLS"
        )

        control_frame.pack(
            fill="x",
            padx=22,
            pady=9
        )

        tk.Label(
            control_frame,
            text="Scheduling algorithm",
            font=("Segoe UI", 9, "bold"),
            bg=self.panel,
            fg=self.muted
        ).pack(
            side="left",
            padx=(0, 10)
        )

        self.algorithm_var = tk.StringVar(
            value="FCFS"
        )

        self.algorithm_dropdown = ttk.Combobox(
            control_frame,
            textvariable=self.algorithm_var,
            values=[
                "FCFS",
                "SJF",
                "Priority",
                "Round Robin"
            ],
            state="readonly",
            width=17,
            font=("Segoe UI", 10)
        )

        self.algorithm_dropdown.pack(
            side="left",
            padx=(0, 18),
            ipady=4
        )

        tk.Label(
            control_frame,
            text="Time quantum",
            font=("Segoe UI", 9, "bold"),
            bg=self.panel,
            fg=self.muted
        ).pack(
            side="left",
            padx=(0, 8)
        )

        self.quantum_entry = tk.Entry(
            control_frame,
            width=7,
            font=("Segoe UI", 10),
            bg="#1c2b42",
            fg="#f8fafc",
            insertbackground="white",
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground="#30435f",
            highlightcolor="#6366f1"
        )

        self.quantum_entry.insert(0, "2")

        self.quantum_entry.pack(
            side="left",
            ipady=8,
            padx=(0, 18)
        )

        self.make_button(
            control_frame,
            "▶  Run Simulation",
            self.run_simulation,
            "#0f9f78",
            18
        ).pack(
            side="left",
            padx=(0, 9)
        )

        self.make_button(
            control_frame,
            "▥  Compare Algorithms",
            self.compare_algorithms,
            "#6556c8",
            20
        ).pack(side="left")

        # RESULTS AREA

        self.results_frame = self.make_section(
            content,
            "SIMULATION RESULTS"
        )

        self.results_frame.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=(9, 22)
        )

        self.results_label = tk.Label(
            self.results_frame,
            text="Your simulation results will appear here.\nAdd processes above and select Run Simulation to get started.",
            font=("Segoe UI", 11),
            bg=self.panel,
            fg=self.muted,
            justify="center"
        )

        self.results_label.pack(pady=30)

    # ---------------- ADD PROCESS ----------------

    def add_process(self):

        pid = self.pid_entry.get().strip()

        if not pid:

            messagebox.showerror(
                "Invalid Input",
                "Please enter a Process ID."
            )

            return

        if any(
            str(p["pid"]) == pid
            for p in self.processes
        ):

            messagebox.showerror(
                "Duplicate Process",
                "This Process ID already exists."
            )

            return

        try:

            arrival = int(
                self.arrival_entry.get()
            )

            burst = int(
                self.burst_entry.get()
            )

            priority = int(
                self.priority_entry.get()
            )

            if arrival < 0:
                raise ValueError(
                    "Arrival time cannot be negative."
                )

            if burst <= 0:
                raise ValueError(
                    "Burst time must be greater than zero."
                )

            if priority < 0:
                raise ValueError(
                    "Priority cannot be negative."
                )

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error) if str(error)
                else "Enter valid whole numbers."
            )

            return

        process = {
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "priority": priority
        }

        self.processes.append(process)

        self.process_table.insert(
            "",
            "end",
            values=(
                pid,
                arrival,
                burst,
                priority
            )
        )

        self.pid_entry.delete(0, tk.END)
        self.arrival_entry.delete(0, tk.END)
        self.burst_entry.delete(0, tk.END)
        self.priority_entry.delete(0, tk.END)

    # ---------------- DELETE PROCESS ----------------

    def delete_process(self):

        selected = self.process_table.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a process to delete."
            )

            return

        for item in selected:

            values = self.process_table.item(
                item,
                "values"
            )

            pid = str(values[0])

            self.processes = [
                p for p in self.processes
                if str(p["pid"]) != pid
            ]

            self.process_table.delete(item)

    # ---------------- CLEAR PROCESSES ----------------

    def clear_processes(self):

        self.processes.clear()

        for item in self.process_table.get_children():
            self.process_table.delete(item)

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        self.results_label = tk.Label(
            self.results_frame,
            text="Your simulation results will appear here.\nAdd processes above and select Run Simulation to get started.",
            font=("Segoe UI", 11),
            bg=self.panel,
            fg=self.muted,
            justify="center"
        )

        self.results_label.pack(pady=30)

    # ---------------- TIME QUANTUM ----------------

    def get_quantum(self):

        try:

            quantum = int(
                self.quantum_entry.get()
            )

            if quantum <= 0:
                raise ValueError

            return quantum

        except ValueError:

            messagebox.showerror(
                "Invalid Quantum",
                "Time quantum must be a positive whole number."
            )

            return None

    # ---------------- RUN SIMULATION ----------------

    def run_simulation(self):

        if not self.processes:

            messagebox.showwarning(
                "No Processes",
                "Please add at least one process."
            )

            return

        algorithm = self.algorithm_var.get()

        if algorithm == "FCFS":

            output = fcfs(self.processes)

        elif algorithm == "SJF":

            output = sjf(self.processes)

        elif algorithm == "Priority":

            output = priority_scheduling(self.processes)

        elif algorithm == "Round Robin":

            quantum = self.get_quantum()

            if quantum is None:
                return

            output = round_robin(
                self.processes,
                quantum
            )

        self.show_results(
            output,
            algorithm
        )

    # ---------------- GANTT CHART ----------------

    def create_gantt_chart(self, parent, gantt, title):

        figure = Figure(
            figsize=(10, 2.35),
            dpi=100,
            facecolor="#111c2f"
        )

        axis = figure.add_subplot(111)
        axis.set_facecolor("#111c2f")

        colors = [
            "#2563eb",
            "#198754",
            "#dc3545",
            "#6f42c1",
            "#fd7e14",
            "#0d9488",
            "#d63384"
        ]

        color_map = {}

        for index, item in enumerate(gantt):

            pid = str(item["pid"])
            start = item["start"]
            end = item["end"]

            duration = end - start

            if pid == "IDLE":

                color = "#adb5bd"

            else:

                if pid not in color_map:

                    color_map[pid] = colors[
                        len(color_map) % len(colors)
                    ]

                color = color_map[pid]

            axis.barh(
                0,
                duration,
                left=start,
                height=0.55,
                color=color,
                edgecolor="#0b1220",
                linewidth=1.2
            )

            axis.text(
                start + duration / 2,
                0,
                pid,
                ha="center",
                va="center",
                color="white" if pid != "IDLE" else "black",
                fontweight="bold"
            )

        # TIME LABELS

        if gantt:

            first_start = min(
                item["start"] for item in gantt
            )

            last_end = max(
                item["end"] for item in gantt
            )

            for item in gantt:

                axis.text(
                    item["start"],
                    -0.38,
                    str(item["start"]),
                    ha="center",
                    fontsize=9
                )

            axis.text(
                last_end,
                -0.38,
                str(last_end),
                ha="center",
                fontsize=9
            )

            axis.set_xlim(
                first_start,
                last_end
            )

        axis.set_yticks([])

        axis.set_xlabel(
            "CPU TIME",
            color="#a9bad0",
            labelpad=9
        )

        axis.set_title(
            title,
            fontweight="bold",
            color="#e5edf8",
            pad=14
        )

        axis.xaxis.set_major_locator(
            MaxNLocator(integer=True)
        )

        axis.grid(
            axis="x",
            linestyle="--",
            alpha=0.25,
            color="#91a4bd"
        )

        axis.tick_params(
            colors="#a9bad0"
        )

        for spine in axis.spines.values():
            spine.set_color("#30435f")

        figure.tight_layout()

        chart_canvas = FigureCanvasTkAgg(
            figure,
            master=parent
        )

        chart_canvas.draw()

        chart_canvas.get_tk_widget().pack(
            fill="x",
            padx=10,
            pady=5
        )

        return chart_canvas

    # ---------------- SHOW RESULTS ----------------

    def show_results(self, output, algorithm):

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        self.create_gantt_chart(
            self.results_frame,
            output["gantt"],
            algorithm + " Gantt Chart"
        )

        columns = (
            "PID",
            "Arrival",
            "Burst",
            "Completion",
            "Turnaround",
            "Waiting",
            "Response"
        )

        table = ttk.Treeview(
            self.results_frame,
            columns=columns,
            show="headings",
            height=5
        )

        for column in columns:

            table.heading(
                column,
                text=column
            )

            table.column(
                column,
                width=115,
                anchor="center"
            )

        table.pack(
            fill="x",
            padx=10,
            pady=10
        )

        total_wt = 0
        total_tat = 0
        total_rt = 0

        for result in output["results"]:

            table.insert(
                "",
                "end",
                values=(
                    result["pid"],
                    result["arrival"],
                    result["burst"],
                    result["ct"],
                    result["tat"],
                    result["wt"],
                    result["rt"]
                )
            )

            total_wt += result["wt"]
            total_tat += result["tat"]
            total_rt += result["rt"]

        count = len(output["results"])

        avg_wt = total_wt / count
        avg_tat = total_tat / count
        avg_rt = total_rt / count

        average_text = (
            f"Average Waiting Time: {avg_wt:.2f}     "
            f"Average Turnaround Time: {avg_tat:.2f}     "
            f"Average Response Time: {avg_rt:.2f}"
        )

        tk.Label(
            self.results_frame,
            text=average_text,
            font=("Arial", 11, "bold"),
            bg="#111c2f",
            fg="#34d399"
        ).pack(pady=10)

    # ---------------- COMPARE ALGORITHMS ----------------

    def compare_algorithms(self):

        if not self.processes:

            messagebox.showwarning(
                "No Processes",
                "Please add processes before comparing."
            )

            return

        quantum = self.get_quantum()

        if quantum is None:
            return

        algorithms = {
            "FCFS": fcfs(self.processes),
            "SJF": sjf(self.processes),
            "Priority": priority_scheduling(self.processes),
            "Round Robin": round_robin(
                self.processes,
                quantum
            )
        }

        names = list(algorithms.keys())

        waiting_times = []
        turnaround_times = []
        response_times = []

        for name in names:

            results = algorithms[name]["results"]
            count = len(results)

            avg_wt = sum(
                item["wt"] for item in results
            ) / count

            avg_tat = sum(
                item["tat"] for item in results
            ) / count

            avg_rt = sum(
                item["rt"] for item in results
            ) / count

            waiting_times.append(avg_wt)
            turnaround_times.append(avg_tat)
            response_times.append(avg_rt)

        # COMPARISON WINDOW

        window = tk.Toplevel(self.root)

        window.title("Algorithm Comparison")
        window.geometry("1050x850")
        window.configure(bg="#0b1220")

        tk.Label(
            window,
            text="ALGORITHM PERFORMANCE COMPARISON",
            font=("Arial", 18, "bold"),
            bg="#111c2f",
            fg="#e5edf8"
        ).pack(pady=15)

        # COMPARISON CHART

        figure = Figure(
            figsize=(9, 3.5),
            dpi=100,
            facecolor="#111c2f"
        )

        axis = figure.add_subplot(111)
        axis.set_facecolor("#111c2f")

        x = list(range(len(names)))
        width = 0.24

        axis.bar(
            [i - width for i in x],
            waiting_times,
            width,
            label="Waiting Time"
        )

        axis.bar(
            x,
            turnaround_times,
            width,
            label="Turnaround Time"
        )

        axis.bar(
            [i + width for i in x],
            response_times,
            width,
            label="Response Time"
        )

        axis.set_xticks(x)
        axis.set_xticklabels(names)

        axis.set_ylabel(
            "Average Time",
            color="#a9bad0"
        )

        axis.set_title(
            "Performance of Scheduling Algorithms",
            color="#e5edf8",
            pad=12
        )

        axis.legend(
            facecolor="#17243a",
            edgecolor="#30435f",
            labelcolor="#e5edf8"
        )

        axis.grid(
            axis="y",
            linestyle="--",
            alpha=0.25,
            color="#91a4bd"
        )

        axis.tick_params(
            colors="#a9bad0"
        )

        for spine in axis.spines.values():
            spine.set_color("#30435f")

        figure.tight_layout()

        chart_canvas = FigureCanvasTkAgg(
            figure,
            master=window
        )

        chart_canvas.draw()

        chart_canvas.get_tk_widget().pack(
            fill="x",
            padx=20,
            pady=10
        )

        # COMPARISON TABLE

        table_frame = tk.LabelFrame(
            window,
            text="Numerical Comparison",
            font=("Arial", 12, "bold"),
            bg="#111c2f",
            fg="#22d3ee",
            padx=10,
            pady=10
        )

        table_frame.pack(
            fill="x",
            padx=25,
            pady=10
        )

        columns = (
            "Algorithm",
            "Avg Waiting Time",
            "Avg Turnaround Time",
            "Avg Response Time"
        )

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=4
        )

        for column in columns:

            table.heading(
                column,
                text=column
            )

            table.column(
                column,
                width=200,
                anchor="center"
            )

        table.pack(fill="x")

        for i, name in enumerate(names):

            table.insert(
                "",
                "end",
                values=(
                    name,
                    f"{waiting_times[i]:.2f}",
                    f"{turnaround_times[i]:.2f}",
                    f"{response_times[i]:.2f}"
                )
            )

        # BEST ALGORITHM RECOMMENDATION

        best_waiting = names[
            waiting_times.index(min(waiting_times))
        ]

        best_turnaround = names[
            turnaround_times.index(min(turnaround_times))
        ]

        best_response = names[
            response_times.index(min(response_times))
        ]

        analysis_frame = tk.LabelFrame(
            window,
            text="Performance Analysis",
            font=("Arial", 12, "bold"),
            bg="#111c2f",
            fg="#22d3ee",
            padx=20,
            pady=10
        )

        analysis_frame.pack(
            padx=25,
            pady=15,
            fill="x"
        )

        recommendations = [
            (
                "Lowest Average Waiting Time",
                best_waiting
            ),
            (
                "Lowest Average Turnaround Time",
                best_turnaround
            ),
            (
                "Lowest Average Response Time",
                best_response
            )
        ]

        for label, winner in recommendations:

            tk.Label(
                analysis_frame,
                text=f"{label}: {winner}",
                font=("Arial", 11, "bold"),
                fg="#34d399",
                bg="#111c2f"
            ).pack(pady=6)


# ---------------- RUN APPLICATION ----------------

def main():

    root = tk.Tk()

    app = CPUSchedulingDashboard(root)

    root.mainloop()


if __name__ == "__main__":
    main()