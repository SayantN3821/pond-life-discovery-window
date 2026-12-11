
import tkinter as tk
from tkinter import messagebox
import math


class PondLifeDiscovery:

    def __init__(self, root):
        self.root = root
        self.root.title("Pond Life Discovery Window")
        self.root.geometry("950x750")
        self.root.minsize(750, 650)
        self.root.configure(bg="#e8f5e9")

        self.canvas_width = 780
        self.canvas_height = 430
        self.magnifier_radius = 75

        self.discovered = set()
        self.magnifier_x = 390
        self.magnifier_y = 215

        self.creatures = [
            {"name": "Golden Fish", "x": 210, "y": 190,
             "emoji": "🐠", "description": "A colorful fish swimming in the pond."},

            {"name": "Green Frog", "x": 520, "y": 270,
             "emoji": "🐸", "description": "A frog resting near the pond plants."},

            {"name": "Water Turtle", "x": 650, "y": 185,
             "emoji": "🐢", "description": "A turtle enjoying the freshwater pond."},

            {"name": "Dragonfly", "x": 370, "y": 95,
             "emoji": "🦋", "description": "A flying insect near the pond surface."},

            {"name": "Water Lily", "x": 130, "y": 300,
             "emoji": "🌸", "description": "A beautiful flower floating on water."},

            {"name": "Small Snail", "x": 440, "y": 350,
             "emoji": "🐌", "description": "A small snail near the pond bottom."},

            {"name": "Water Plant", "x": 700, "y": 330,
             "emoji": "🌿", "description": "An aquatic plant growing underwater."},

            {"name": "Little Crab", "x": 300, "y": 365,
             "emoji": "🦀", "description": "A tiny crab hiding near the pond floor."}
        ]

        self.create_interface()
        self.draw_scene()

    def create_interface(self):

        tk.Label(
            self.root,
            text="🌿 Pond Life Discovery Window",
            font=("Arial", 23, "bold"),
            bg="#e8f5e9",
            fg="#14532d"
        ).pack(pady=(15, 5))

        tk.Label(
            self.root,
            text="Explore the pond and discover hidden aquatic life!",
            font=("Arial", 11),
            bg="#e8f5e9",
            fg="#426b50"
        ).pack(pady=5)

        main = tk.Frame(
            self.root,
            bg="white",
            padx=15,
            pady=12
        )
        main.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=12
        )

        tk.Label(
            main,
            text="Move your mouse over the pond using the magnifier",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#166534"
        ).pack(pady=8)

        self.canvas = tk.Canvas(
            main,
            width=self.canvas_width,
            height=self.canvas_height,
            bg="#b3e5fc",
            highlightthickness=2,
            highlightbackground="#287a91"
        )
        self.canvas.pack(pady=5)

        self.canvas.bind(
            "<Motion>",
            self.on_mouse_move
        )

        self.canvas.bind(
            "<Leave>",
            self.on_mouse_leave
        )

        info = tk.Frame(main, bg="white")
        info.pack(fill="x", pady=10)

        self.counter_label = tk.Label(
            info,
            text="Discovered: 0 / 8",
            font=("Arial", 13, "bold"),
            bg="#dcfce7",
            fg="#166534",
            padx=15,
            pady=10
        )
        self.counter_label.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        self.status_label = tk.Label(
            info,
            text="Keep exploring!",
            font=("Arial", 12, "bold"),
            bg="#e0f2fe",
            fg="#075985",
            padx=15,
            pady=10
        )
        self.status_label.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        tk.Label(
            main,
            text="Discovered Pond Life",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#14532d"
        ).pack(pady=5)

        self.discovery_list = tk.Listbox(
            main,
            height=5,
            font=("Arial", 11),
            bg="#f0fdf4",
            fg="#14532d",
            relief="flat",
            selectbackground="#86efac"
        )
        self.discovery_list.pack(
            fill="x",
            padx=5,
            pady=5
        )

        controls = tk.Frame(main, bg="white")
        controls.pack(pady=10)

        tk.Label(
            controls,
            text="Magnifier size:",
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(side="left", padx=5)

        self.zoom_slider = tk.Scale(
            controls,
            from_=40,
            to=110,
            orient="horizontal",
            command=self.change_zoom,
            bg="white",
            highlightthickness=0,
            length=150
        )
        self.zoom_slider.set(75)
        self.zoom_slider.pack(side="left", padx=5)

        tk.Button(
            controls,
            text="Reset Discovery",
            command=self.reset_discovery,
            bg="#15803d",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=8,
            relief="flat"
        ).pack(side="left", padx=15)

        tk.Label(
            main,
            text="Tip: Move the circular magnifier over the pond to reveal hidden creatures.",
            font=("Arial", 9),
            bg="white",
            fg="#64748b"
        ).pack(pady=5)

    def draw_scene(self):

        self.canvas.delete("all")

        w = self.canvas_width
        h = self.canvas_height

        # Sky and distant pond background
        self.canvas.create_rectangle(
            0, 0, w, h,
            fill="#a5dff0",
            outline=""
        )

        # Distant greenery
        self.canvas.create_rectangle(
            0, 0, w, 70,
            fill="#a7d98c",
            outline=""
        )

        # Pond water
        self.canvas.create_rectangle(
            0, 65, w, h,
            fill="#38bdf8",
            outline=""
        )

        # Water ripples
        for x, y in [
            (80, 150), (350, 150), (600, 120),
            (160, 250), (550, 300), (730, 220)
        ]:
            self.canvas.create_arc(
                x, y, x + 60, y + 15,
                start=0,
                extent=180,
                style="arc",
                outline="#dff6ff",
                width=2
            )

        # Pond floor
        self.canvas.create_rectangle(
            0, 390, w, h,
            fill="#b69a6c",
            outline=""
        )

        # Reeds
        for x in [35, 75, 740, 765]:
            self.canvas.create_line(
                x, 75, x - 8, 25,
                fill="#166534",
                width=5
            )
            self.canvas.create_line(
                x, 75, x + 10, 35,
                fill="#15803d",
                width=5
            )

        # Lily pads
        for x, y in [
            (100, 260), (160, 280),
            (550, 145), (680, 290)
        ]:
            self.canvas.create_oval(
                x, y, x + 65, y + 28,
                fill="#22a447",
                outline="#166534",
                width=2
            )

        # Sunlight
        self.canvas.create_oval(
            700, 12, 750, 62,
            fill="#fde68a",
            outline="#f59e0b"
        )

        # Show discovered creatures outside the magnifier
        for creature in self.creatures:
            if creature["name"] in self.discovered:
                self.draw_creature(creature)

        # Draw magnifier
        self.draw_magnifier()

    def draw_creature(self, creature):

        x = creature["x"]
        y = creature["y"]

        self.canvas.create_text(
            x, y,
            text=creature["emoji"],
            font=("Arial", 24),
            tags="creature"
        )

        self.canvas.create_text(
            x, y + 25,
            text=creature["name"],
            font=("Arial", 8, "bold"),
            fill="#064e3b",
            tags="creature"
        )

    def draw_magnifier(self):

        x = self.magnifier_x
        y = self.magnifier_y
        r = self.magnifier_radius

        # Magnifier lens
        self.canvas.create_oval(
            x - r, y - r,
            x + r, y + r,
            fill="#e0f2fe",
            stipple="gray25",
            outline="#075985",
            width=4,
            tags="magnifier"
        )

        # Reveal hidden creatures inside the lens
        for creature in self.creatures:

            distance = math.sqrt(
                (creature["x"] - x) ** 2 +
                (creature["y"] - y) ** 2
            )

            if (
                distance <= r - 10 and
                creature["name"] not in self.discovered
            ):
                self.canvas.create_text(
                    creature["x"],
                    creature["y"],
                    text=creature["emoji"],
                    font=("Arial", 25, "bold"),
                    tags="magnifier"
                )

                self.canvas.create_text(
                    creature["x"],
                    creature["y"] + 25,
                    text="Hidden life!",
                    font=("Arial", 8, "bold"),
                    fill="#064e3b",
                    tags="magnifier"
                )

        # Lens crosshair
        self.canvas.create_line(
            x - 10, y, x + 10, y,
            fill="#075985",
            width=2,
            tags="magnifier"
        )

        self.canvas.create_line(
            x, y - 10, x, y + 10,
            fill="#075985",
            width=2,
            tags="magnifier"
        )

    def on_mouse_move(self, event):

        self.magnifier_x = event.x
        self.magnifier_y = event.y

        self.check_discoveries()
        self.draw_scene()

    def on_mouse_leave(self, event):

        self.draw_scene()

    def check_discoveries(self):

        newly_found = []

        for creature in self.creatures:

            distance = math.sqrt(
                (creature["x"] - self.magnifier_x) ** 2 +
                (creature["y"] - self.magnifier_y) ** 2
            )

            if (
                distance <= self.magnifier_radius - 10
                and creature["name"] not in self.discovered
            ):
                self.discovered.add(creature["name"])
                newly_found.append(creature)

        for creature in newly_found:

            self.discovery_list.insert(
                tk.END,
                f'{creature["emoji"]} {creature["name"]}'
            )

            self.status_label.config(
                text=f'Found: {creature["name"]}!'
            )

        self.counter_label.config(
            text=f"Discovered: {len(self.discovered)} / {len(self.creatures)}"
        )

        if len(self.discovered) == len(self.creatures):

            self.status_label.config(
                text="Amazing! All pond life discovered!"
            )

            messagebox.showinfo(
                "Congratulations!",
                "You discovered all 8 pond life objects!"
            )

    def change_zoom(self, value):

        self.magnifier_radius = int(float(value))

        self.draw_scene()

    def reset_discovery(self):

        self.discovered.clear()

        self.discovery_list.delete(
            0,
            tk.END
        )

        self.magnifier_x = 390
        self.magnifier_y = 215

        self.counter_label.config(
            text="Discovered: 0 / 8"
        )

        self.status_label.config(
            text="Keep exploring!"
        )

        self.draw_scene()


if __name__ == "__main__":

    root = tk.Tk()

    app = PondLifeDiscovery(root)

    root.mainloop()
