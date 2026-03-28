from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from db import get_connection


class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ------------ all variables --------------
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_sup_invoice = StringVar()
        self.var_name = StringVar()
        self.var_contact = StringVar()

        # ---------- Search Frame -------------
        Label(self.root, text="Invoice No.", bg="white",
              font=("goudy old style", 15)).place(x=700, y=80)

        Entry(self.root, textvariable=self.var_searchtxt,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=850, y=80, width=160)

        Button(self.root, command=self.search, text="Search",
               font=("goudy old style", 15),
               bg="#4caf50", fg="white",
               cursor="hand2").place(x=980, y=79, width=100, height=28)

        # -------------- title ---------------
        Label(self.root, text="Supplier Details",
              font=("goudy old style", 20, "bold"),
              bg="#0f4d7d", fg="white").place(x=50, y=10, width=1000, height=40)

        # ---------- content ---------------
        self._create_form_fields()

        # -------------- buttons -----------------
        Button(self.root, text="Save", command=self.add,
               font=("goudy old style", 15),
               bg="#2196f3", fg="white",
               cursor="hand2").place(x=180, y=370, width=110, height=35)

        Button(self.root, text="Update", command=self.update,
               font=("goudy old style", 15),
               bg="#4caf50", fg="white",
               cursor="hand2").place(x=300, y=370, width=110, height=35)

        Button(self.root, text="Delete", command=self.delete,
               font=("goudy old style", 15),
               bg="#f44336", fg="white",
               cursor="hand2").place(x=420, y=370, width=110, height=35)

        Button(self.root, text="Clear", command=self.clear,
               font=("goudy old style", 15),
               bg="#607d8b", fg="white",
               cursor="hand2").place(x=540, y=370, width=110, height=35)

        # ------------ supplier details -------------
        self._create_table()

        self.show()

    # ---------- UI Helpers ----------
    def _create_form_fields(self):
        Label(self.root, text="Invoice No.",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=80)

        Entry(self.root, textvariable=self.var_sup_invoice,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=180, y=80, width=180)

        Label(self.root, text="Name",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=120)

        Entry(self.root, textvariable=self.var_name,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=180, y=120, width=180)

        Label(self.root, text="Contact",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=160)

        Entry(self.root, textvariable=self.var_contact,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=180, y=160, width=180)

        Label(self.root, text="Description",
              font=("goudy old style", 15),
              bg="white").place(x=50, y=200)

        self.txt_desc = Text(self.root,
                             font=("goudy old style", 15),
                             bg="lightyellow")
        self.txt_desc.place(x=180, y=200, width=470, height=120)

    def _create_table(self):
        sup_frame = Frame(self.root, bd=3, relief=RIDGE)
        sup_frame.place(x=700, y=120, width=380, height=350)

        scrolly = Scrollbar(sup_frame, orient=VERTICAL)
        scrollx = Scrollbar(sup_frame, orient=HORIZONTAL)

        self.SupplierTable = ttk.Treeview(
            sup_frame,
            columns=("invoice", "name", "contact", "desc", "last_updated"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        scrollx.config(command=self.SupplierTable.xview)
        scrolly.config(command=self.SupplierTable.yview)

        self.SupplierTable.heading("invoice", text="Invoice")
        self.SupplierTable.heading("name", text="Name")
        self.SupplierTable.heading("contact", text="Contact")
        self.SupplierTable.heading("desc", text="Description")
        self.SupplierTable.heading("last_updated", text="Last Updated")

        self.SupplierTable["show"] = "headings"

        self.SupplierTable.column("invoice", width=90)
        self.SupplierTable.column("name", width=100)
        self.SupplierTable.column("contact", width=100)
        self.SupplierTable.column("desc", width=100)
        self.SupplierTable.column("last_updated", width=150)

        self.SupplierTable.pack(fill=BOTH, expand=1)
        self.SupplierTable.bind("<ButtonRelease-1>", self.get_data)

    # ---------- Database Helpers ----------
    def _get_connection(self):
        return get_connection()

    def _fetch_supplier(self, invoice):
        con = self._get_connection()
        cur = con.cursor()
        cur.execute("Select * from supplier where invoice=?", (invoice,))
        return cur.fetchone()

    # -----------------------------------------------------------------------------------------------------
    def add(self):
        try:
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Invoice must be required", parent=self.root)
                return

            if self._fetch_supplier(self.var_sup_invoice.get()):
                messagebox.showerror("Error", "Invoice no. is already assigned", parent=self.root)
                return

            con = self._get_connection()
            cur = con.cursor()

            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute(
                "insert into supplier(invoice,name,contact,desc, last_updated) values(?,?,?,?,?)",
                (
                    self.var_sup_invoice.get(),
                    self.var_name.get(),
                    self.var_contact.get(),
                    self.txt_desc.get('1.0', END),
                    now
                )
            )
            con.commit()

            messagebox.showinfo("Success", "Supplier Added Successfully", parent=self.root)
            self.clear()
            self.show()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        try:
            con = self._get_connection()
            cur = con.cursor()

            cur.execute("select * from supplier")
            rows = cur.fetchall()

            self.SupplierTable.delete(*self.SupplierTable.get_children())

            for row in rows:
                last_updated = row[4] if len(row) > 4 else ""  
                self.SupplierTable.insert('', END, values=(
                    row[0], row[1], row[2], row[3], last_updated
                ))

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def get_data(self, ev):
        selected_item = self.SupplierTable.focus()
        content = self.SupplierTable.item(selected_item)
        row = content.get('values', [])

        if row:
            self.var_sup_invoice.set(row[0])
            self.var_name.set(row[1])
            self.var_contact.set(row[2])
            self.txt_desc.delete('1.0', END)
            self.txt_desc.insert(END, row[3])

    def update(self):
        try:
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Invoice must be required", parent=self.root)
                return

            if not self._fetch_supplier(self.var_sup_invoice.get()):
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
                return

            con = self._get_connection()
            cur = con.cursor()

            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute(
                "update supplier set name=?,contact=?,desc=?, last_updated=? where invoice=?",
                (
                    self.var_name.get(),
                    self.var_contact.get(),
                    self.txt_desc.get('1.0', END),
                    now,
                    self.var_sup_invoice.get()
                )
            )
            con.commit()

            messagebox.showinfo("Success", "Supplier Updated Successfully", parent=self.root)
            self.show()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def delete(self):
        try:
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Invoice No. must be required", parent=self.root)
                return

            if not self._fetch_supplier(self.var_sup_invoice.get()):
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
                return

            op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
            if op:
                con = self._get_connection()
                cur = con.cursor()

                cur.execute("delete from supplier where invoice=?", (self.var_sup_invoice.get(),))
                con.commit()

                messagebox.showinfo("Delete", "Supplier Deleted Successfully", parent=self.root)
                self.clear()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.txt_desc.delete('1.0', END)
        self.var_searchtxt.set("")
        self.show()

    def search(self):
        try:
            if self.var_searchtxt.get() == "":
                messagebox.showerror("Error", "Invoice No. should be required", parent=self.root)
                return

            row = self._fetch_supplier(self.var_searchtxt.get())

            if row:
                self.SupplierTable.delete(*self.SupplierTable.get_children())
                last_updated = row[4] if len(row) > 4 else ""  
                self.SupplierTable.insert('', END, values=(
                    row[0], row[1], row[2], row[3], last_updated
                ))
            else:
                messagebox.showerror("Error", "No record found!!!", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")


if __name__ == "__main__":
    root = Tk()
    obj = supplierClass(root)
    root.mainloop()