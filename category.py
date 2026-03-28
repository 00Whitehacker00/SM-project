from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from db import get_connection

class categoryClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        #------------ variables -------------
        self.var_cat_id = StringVar()
        self.var_name = StringVar()

        #--------------- title ---------------------
        lbl_title = Label(self.root, text="Manage Product Category",
                          font=("goudy old style", 30),
                          bg="#184a45", fg="white", bd=3, relief=RIDGE)\
                          .pack(side=TOP, fill=X, padx=10, pady=20)

        lbl_mame = Label(self.root, text="Enter Category Name",
                         font=("goudy old style", 30),
                         bg="white").place(x=50, y=100)

        txt_mame = Entry(self.root, textvariable=self.var_name,
                         bg="lightyellow",
                         font=("goudy old style", 18))\
                         .place(x=50, y=170, width=300)

        btn_add = Button(self.root, text="ADD", command=self.add,
                         font=("goudy old style", 15),
                         bg="#4caf50", fg="white", cursor="hand2")\
                         .place(x=360, y=170, width=150, height=30)

        btn_delete = Button(self.root, text="Delete", command=self.delete,
                            font=("goudy old style", 15),
                            bg="red", fg="white", cursor="hand2")\
                            .place(x=520, y=170, width=150, height=30)

        #------------ category details -------------
        cat_frame = Frame(self.root, bd=3, relief=RIDGE)
        cat_frame.place(x=700, y=100, width=380, height=100)

        scrolly = Scrollbar(cat_frame, orient=VERTICAL)
        scrollx = Scrollbar(cat_frame, orient=HORIZONTAL)

        self.CategoryTable = ttk.Treeview(
            cat_frame,
            columns=("cid", "name", "last_updated"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CategoryTable.xview)
        scrolly.config(command=self.CategoryTable.yview)

        self.CategoryTable.heading("cid", text="C ID")
        self.CategoryTable.heading("name", text="Name")
        self.CategoryTable.heading("last_updated", text="Last Updated") 

        self.CategoryTable["show"] = "headings"
        self.CategoryTable.column("cid", width=90)
        self.CategoryTable.column("name", width=100)
        self.CategoryTable.column("last_updated", width=150)

        self.CategoryTable.pack(fill=BOTH, expand=1)
        self.CategoryTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

        #----------------- images ---------------------
        self.im1 = self.load_image("Inventory-Management-System/images/cat.jpg")
        self.lbl_im1 = Label(self.root, image=self.im1, bd=2, relief=RAISED)
        self.lbl_im1.place(x=50, y=220)

        self.im2 = self.load_image("Inventory-Management-System/images/category.jpg")
        self.lbl_im2 = Label(self.root, image=self.im2, bd=2, relief=RAISED)
        self.lbl_im2.place(x=580, y=220)

#----------------------------------------------------------------------------------
    def get_connection(self):
        return get_connection()

    def load_image(self, path):
        img = Image.open(path)
        img = img.resize((500, 250))
        return ImageTk.PhotoImage(img)

    def add(self):
        name = self.var_name.get().strip()

        if name == "":
            messagebox.showerror("Error", "Category Name must be required", parent=self.root)
            return

        con = self.get_connection()
        cur = con.cursor()

        try:
            cur.execute("SELECT * FROM category WHERE name=?", (name,))
            if cur.fetchone():
                messagebox.showerror("Error", "Category already present", parent=self.root)
                return

            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute(
                "insert into category(name,last_updated) values(?,?)",
                (name, now)
            )
            con.commit()
            
            messagebox.showinfo("Success", "Category Added Successfully", parent=self.root)
            self.clear()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        con = self.get_connection()
        cur = con.cursor()

        try:
            cur.execute("SELECT * FROM category")
            rows = cur.fetchall()

            self.CategoryTable.delete(*self.CategoryTable.get_children())
            for row in rows:
                last_updated = row[2] if len(row) > 2 else ""  
                self.CategoryTable.insert('', END, values=(
                    row[0], row[1], last_updated
                ))

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_name.set("")
        self.show()

    def get_data(self, ev):
        selected = self.CategoryTable.focus()
        if not selected:
            return

        content = self.CategoryTable.item(selected)
        row = content.get('values', [])

        if row:
            self.var_cat_id.set(row[0])
            self.var_name.set(row[1])

    def delete(self):
        cid = self.var_cat_id.get()

        if cid == "":
            messagebox.showerror("Error", "Category name must be required", parent=self.root)
            return

        con = self.get_connection()
        cur = con.cursor()

        try:
            cur.execute("SELECT * FROM category WHERE cid=?", (cid,))
            if not cur.fetchone():
                messagebox.showerror("Error", "Invalid Category Name", parent=self.root)
                return

            op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
            if op:
                cur.execute("DELETE FROM category WHERE cid=?", (cid,))
                con.commit()

                messagebox.showinfo("Delete", "Category Deleted Successfully", parent=self.root)
                self.clear()
                self.var_cat_id.set("")
                self.var_name.set("")

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")


if __name__ == "__main__":
    root = Tk()
    obj = categoryClass(root)
    root.mainloop()