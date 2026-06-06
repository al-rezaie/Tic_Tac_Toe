from tkinter import Button, Tk, messagebox

class Btn:
    # A dictionary that maps buttons grid to their state
    buttons = {}
    changed_buttons = 0
    turn = "p1"
    p1_color = "lightskyblue"
    p2_color = "orchid"
    
    def __init__(self, grid: str):
        self.grid = grid
        self.color = "beige" # E -> Empty, X -> First Player, O -> Second Player
        self.btn = None
        
    def create_btn(self, location):
        btn = Button(
            master=location,
            command=self.update_btn,
            width="50",
            height="50",
            bg=self.color,
            activebackground=self.color,
            )
        self.btn = btn
        Btn.buttons[self.grid] = self.color
    
    def update_btn(self):
        if self.color == "beige":
            match Btn.turn[1]:
                case "1":
                    self.color = Btn.p1_color
                    Btn.turn = "p2"
                case _:
                    self.color = Btn.p2_color
                    Btn.turn = "p1"
            Btn.changed_buttons += 1
        
        self.btn.config(bg=self.color, activebackground=self.color)
        Btn.buttons[self.grid] = self.color
        
        win = Btn.check_win()
        if win[1] != "0":
            messagebox.showinfo("Finished",f"Player {win[1]} Won!")
            root.after(5000, root.destroy)
            exit()
            
        if Btn.changed_buttons == 9:
            messagebox.showinfo("Finished", "Draw")
            root.after(5000, root.destroy)
            exit()
    
    @classmethod
    def check_win(*args):
        if Btn.buttons["00"] != "beige":
            if(Btn.buttons["00"] == Btn.buttons["01"] == Btn.buttons["02"]):
                return "p1" if Btn.buttons["00"] == Btn.p1_color else "p2"
            if(Btn.buttons["00"] == Btn.buttons["10"] == Btn.buttons["20"]):
                return "p1" if Btn.buttons["00"] == Btn.p1_color else "p2"
            if(Btn.buttons["00"] == Btn.buttons["11"] == Btn.buttons["22"]):
                return "p1" if Btn.buttons["00"] == Btn.p1_color else "p2"

        if Btn.buttons["22"] != "beige":
            if(Btn.buttons["20"] == Btn.buttons["21"] == Btn.buttons["22"]):
                return "p1" if Btn.buttons["22"] == Btn.p1_color else "p2"
            if(Btn.buttons["02"] == Btn.buttons["12"] == Btn.buttons["22"]):
                return "p1" if Btn.buttons["22"] == Btn.p1_color else "p2"
            
        if Btn.buttons["11"] != "beige":
            if(Btn.buttons["11"] == Btn.buttons["20"] == Btn.buttons["02"]):
                return "p1" if Btn.buttons["11"] == Btn.p1_color else "p2"
            if(Btn.buttons["11"] == Btn.buttons["01"] == Btn.buttons["21"]):
                return "p1" if Btn.buttons["11"] == Btn.p1_color else "p2"
            if(Btn.buttons["11"] == Btn.buttons["10"] == Btn.buttons["12"]):
                return "p1" if Btn.buttons["11"] == Btn.p1_color else "p2"
            
        return "p0"
    
    
root = Tk()
root.resizable(False, False)
root.geometry("600x600")

for i in range(3):
    for j in range(3):
        grid = f"{i}{j}"
        x = (200 * i) 
        y = (200 * j) 
        
        b = Btn(grid)
        b.create_btn(root)
        b.btn.place(x=x, y=y)
        
root.mainloop()