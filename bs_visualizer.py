import tkinter as tk
from tkinter import ttk

# --- Code Templates ---
CODE_STANDARD = """def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1"""

CODE_LEFTMOST = """def leftmost_bs(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left"""

CODE_RIGHTMOST = """def rightmost_bs(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left - 1"""

class BinarySearchVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Binary Search Visualizer")
        self.root.geometry("900x500")
        
        # Data
        self.arr = [1, 2, 4, 4, 4, 5, 7, 9, 10]
        self.target = 4
        self.generator = None
        
        self.setup_ui()
        self.set_algorithm("Standard")

    def setup_ui(self):
        # Top Frame for controls
        control_frame = tk.Frame(self.root, pady=10)
        control_frame.pack(side=tk.TOP, fill=tk.X)
        
        tk.Label(control_frame, text=f"Target: {self.target}", font=("Arial", 14, "bold")).pack(side=tk.LEFT, padx=20)
        
        self.algo_var = tk.StringVar(value="Standard")
        for algo in ["Standard", "Leftmost", "Rightmost"]:
            tk.Radiobutton(control_frame, text=algo, variable=self.algo_var, value=algo, 
                           command=lambda a=algo: self.set_algorithm(a)).pack(side=tk.LEFT, padx=5)
            
        tk.Button(control_frame, text="Reset / Start", command=self.reset_search).pack(side=tk.LEFT, padx=20)
        tk.Button(control_frame, text="Next Step", command=self.next_step, bg="#d9edf7").pack(side=tk.LEFT, padx=5)

        # Main Split Frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        # Left Canvas for Array
        self.canvas = tk.Canvas(main_frame, bg="white", width=500)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Right Text Widget for Code
        self.code_text = tk.Text(main_frame, width=40, font=("Courier", 12), bg="#f4f4f4")
        self.code_text.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.code_text.tag_configure("highlight", background="#FFFF99") # Light yellow for code highlight

    def set_algorithm(self, algo_name):
        self.code_text.config(state=tk.NORMAL)
        self.code_text.delete("1.0", tk.END)
        if algo_name == "Standard":
            self.code_text.insert(tk.END, CODE_STANDARD)
        elif algo_name == "Leftmost":
            self.code_text.insert(tk.END, CODE_LEFTMOST)
        elif algo_name == "Rightmost":
            self.code_text.insert(tk.END, CODE_RIGHTMOST)
        self.code_text.config(state=tk.DISABLED)
        self.reset_search()

    def reset_search(self):
        algo = self.algo_var.get()
        if algo == "Standard":
            self.generator = self.gen_standard()
        elif algo == "Leftmost":
            self.generator = self.gen_leftmost()
        elif algo == "Rightmost":
            self.generator = self.gen_rightmost()
            
        self.draw_array(None, None, None)
        self.highlight_code(1)

    def next_step(self):
        if self.generator:
            try:
                line_idx, left, right, mid = next(self.generator)
                self.draw_array(left, right, mid)
                self.highlight_code(line_idx)
            except StopIteration:
                self.generator = None

    def draw_array(self, left, right, mid):
        self.canvas.delete("all")
        box_width = 40
        box_height = 40
        start_x = 50
        start_y = 200
        
        for i, val in enumerate(self.arr):
            x0 = start_x + i * box_width
            y0 = start_y
            x1 = x0 + box_width
            y1 = y0 + box_height
            
            # Draw box and text
            self.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="black")
            self.canvas.create_text(x0 + box_width/2, y0 + box_height/2, text=str(val), font=("Arial", 12))
            self.canvas.create_text(x0 + box_width/2, y0 - 15, text=str(i), font=("Arial", 8), fill="gray")
            
            # Pointers (Left=Green, Right=Yellow, Mid=Blue)
            pointer_y = y1 + 20
            if i == left:
                self.canvas.create_text(x0 + box_width/4, pointer_y, text="L", fill="green", font=("Arial", 14, "bold"))
            if i == right:
                # Offset slightly if multiple pointers are on the same box
                offset = box_width/2 if right == left else box_width/4 
                self.canvas.create_text(x0 + offset, pointer_y, text="R", fill="#D4AF37", font=("Arial", 14, "bold")) # Darker yellow for visibility
            if i == mid:
                offset = box_width*0.75 if mid in (left, right) else box_width/2
                self.canvas.create_text(x0 + offset, pointer_y, text="M", fill="blue", font=("Arial", 14, "bold"))

    def highlight_code(self, line_num):
        self.code_text.tag_remove("highlight", "1.0", tk.END)
        start_index = f"{line_num}.0"
        end_index = f"{line_num}.end"
        self.code_text.tag_add("highlight", start_index, end_index)

    # --- Algorithm Generators ---
    def gen_standard(self):
        yield (2, None, None, None)
        left, right = 0, len(self.arr) - 1
        yield (3, left, right, None)
        
        while left <= right:
            yield (4, left, right, None)
            mid = (left + right) // 2
            
            yield (5, left, right, mid)
            if self.arr[mid] == self.target:
                yield (6, left, right, mid)
                return
            
            yield (7, left, right, mid)
            if self.arr[mid] < self.target:
                yield (8, left, right, mid)
                left = mid + 1
            else:
                yield (9, left, right, mid)
                yield (10, left, right, mid)
                right = mid - 1
            yield (3, left, right, mid)
        yield (11, left, right, None)

    def gen_leftmost(self):
        yield (2, None, None, None)
        left, right = 0, len(self.arr)
        yield (3, left, right, None)
        
        while left < right:
            yield (4, left, right, None)
            mid = (left + right) // 2
            
            yield (5, left, right, mid)
            if self.arr[mid] < self.target:
                yield (6, left, right, mid)
                left = mid + 1
            else:
                yield (7, left, right, mid)
                yield (8, left, right, mid)
                right = mid
            yield (3, left, right, mid)
        yield (9, left, right, None)

    def gen_rightmost(self):
        yield (2, None, None, None)
        left, right = 0, len(self.arr)
        yield (3, left, right, None)
        
        while left < right:
            yield (4, left, right, None)
            mid = (left + right) // 2
            
            yield (5, left, right, mid)
            if self.arr[mid] <= self.target:
                yield (6, left, right, mid)
                left = mid + 1
            else:
                yield (7, left, right, mid)
                yield (8, left, right, mid)
                right = mid
            yield (3, left, right, mid)
        yield (9, left, right, None)

if __name__ == "__main__":
    root = tk.Tk()
    app = BinarySearchVisualizer(root)
    root.mainloop()