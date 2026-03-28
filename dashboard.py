from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import time
import sqlite3
import os

from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productClass
from sales import salesClass

from db import get_connection

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ims.db")

IMAGE_DIR = os.path.join(BASE_DIR, "images")
BILL_DIR = os.path.join(BASE_DIR, "bill")

os.makedirs(BILL_DIR, exist_ok=True)
# ---------------------------------------------------


class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+110+80")
        self.root.resizable(False, False)
        self.root.config(bg="white")

        # ------------- title --------------
        self.icon_title = PhotoImage(file=os.path.join(IMAGE_DIR, "logo1.png"))
        Label(
            self.root,
            text="Inventory Management System",
            image=self.icon_title,
            compound=LEFT,
            font=("times new roman", 40, "bold"),
            bg="#010c48",
            fg="white",
            anchor="w",
            padx=20
        ).place(x=0, y=0, relwidth=1, height=70)

        # ------------ logout button -----------
        Button(
            self.root, text="Logout",
            font=("times new roman", 15, "bold"),
            bg="yellow", cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        # ------------ clock -----------------
        self.lbl_clock = Label(
            self.root,
            text="Welcome to Inventory Management System\t\t Date: DD:MM:YYYY\t\t Time: HH:MM:SS",
            font=("times new roman", 15),
            bg="#4d636d", fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # ---------------- left menu ---------------
        self._create_left_menu()

        # ----------- content ----------------
        self._create_dashboard_labels()

        # ------------ footer -----------------
        Label(
            self.root,
            text="IMS-Inventory Management System",
            font=("times new roman", 12),
            bg="#4d636d", fg="white"
        ).pack(side=BOTTOM, fill=X)

        self.update_content()


    # ---------------- UI BUILDERS ----------------
    def _create_left_menu(self):
        self.MenuLogo = Image.open(os.path.join(IMAGE_DIR, "menu_im.png"))
        self.MenuLogo = self.MenuLogo.resize((200, 200))
        self.MenuLogo = ImageTk.PhotoImage(self.MenuLogo)

        left_menu = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        left_menu.place(x=0, y=102, width=200, height=565)

        Label(left_menu, image=self.MenuLogo).pack(side=TOP, fill=X)

        Label(
            left_menu, text="Menu",
            font=("times new roman", 20),
            bg="#009688"
        ).pack(side=TOP, fill=X)

        self.icon_side = PhotoImage(file=os.path.join(IMAGE_DIR, "side.png"))

        # Menu buttons
        menu_items = [
            ("Employee", self.employee),
            ("Supplier", self.supplier),
            ("Category", self.category),
            ("Products", self.product),
            ("Sales", self.sales),
        ]

        for text, command in menu_items:
            self._create_menu_button(left_menu, text, command)

        # Exit button
        self._create_menu_button(left_menu, "Exit", self.root.destroy)

    def _create_menu_button(self, parent, text, command):
        Button(
            parent,
            text=text,
            command=command,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman", 20, "bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP, fill=X)

    def _create_dashboard_labels(self):
        self.lbl_employee = self._create_stat_label(
            "Total Employee\n{ 0 }", "#33bbf9", 300, 120
        )
        self.lbl_supplier = self._create_stat_label(
            "Total Supplier\n{ 0 }", "#ff5722", 650, 120
        )
        self.lbl_category = self._create_stat_label(
            "Total Category\n{ 0 }", "#009688", 1000, 120
        )
        self.lbl_product = self._create_stat_label(
            "Total Product\n{ 0 }", "#607d8b", 300, 300
        )
        self.lbl_sales = self._create_stat_label(
            "Total Sales\n{ 0 }", "#ffc107", 650, 300
        )

    def _create_stat_label(self, text, bg_color, x, y):
        lbl = Label(
            self.root,
            text=text,
            bd=5,
            relief=RIDGE,
            bg=bg_color,
            fg="white",
            font=("goudy old style", 20, "bold")
        )
        lbl.place(x=x, y=y, height=150, width=300)
        return lbl


    # -------------- functions ----------------
    def _open_new_window(self, cls):
        new_window = Toplevel(self.root)
        cls(new_window)

    def employee(self):
        self._open_new_window(employeeClass)

    def supplier(self):
        self._open_new_window(supplierClass)

    def category(self):
        self._open_new_window(categoryClass)

    def product(self):
        self._open_new_window(productClass)

    def sales(self):
        self._open_new_window(salesClass)

    def _get_table_count(self, cursor, table_name):
        cursor.execute(f"select * from {table_name}")
        return len(cursor.fetchall())

    def update_content(self):
        con = get_connection()
        cur = con.cursor()

        try:
            # Fetch counts using helper
            product_count = self._get_table_count(cur, "product")
            category_count = self._get_table_count(cur, "category")
            employee_count = self._get_table_count(cur, "employee")
            supplier_count = self._get_table_count(cur, "supplier")

            self.lbl_product.config(text=f"Total Product\n[ {product_count} ]")
            self.lbl_category.config(text=f"Total Category\n[ {category_count} ]")
            self.lbl_employee.config(text=f"Total Employee\n[ {employee_count} ]")
            self.lbl_supplier.config(text=f"Total Supplier\n[ {supplier_count} ]")

            bill_count = len(os.listdir(BILL_DIR))
            self.lbl_sales.config(text=f"Total Sales\n[ {bill_count} ]")

            time_ = time.strftime("%I:%M:%S")
            date_ = time.strftime("%d-%m-%Y")

            self.lbl_clock.config(
                text=f"Welcome to Inventory Management System\t\t Date: {date_}\t\t Time: {time_}"
            )

            self.lbl_clock.after(200, self.update_content)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = IMS(root)
    root.mainloop()