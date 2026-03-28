from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from db import get_connection


class employeeClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ------------ all variables --------------
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_emp_id = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_name = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_email = StringVar()
        self.var_pass = StringVar()
        self.var_utype = StringVar()
        self.var_salary = StringVar()

        self._build_ui()
        self.show()


    # ------------ DATABASE HELPER --------------
    def get_connection(self):
        return get_connection()


    # ------------ UI BUILDER --------------
    def _build_ui(self):

        # ---------- Search Frame -------------
        search_frame = LabelFrame(self.root, text="Search Employee",
                                 font=("goudy old style", 12, "bold"),
                                 bd=2, relief=RIDGE, bg="white")
        search_frame.place(x=250, y=20, width=600, height=70)

        cmb_search = ttk.Combobox(
            search_frame,
            textvariable=self.var_searchby,
            values=("Select", "Email", "Name", "Contact"),
            state='readonly',
            justify=CENTER,
            font=("goudy old style", 15)
        )
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        Entry(search_frame, textvariable=self.var_searchtxt,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=200, y=10)

        Button(search_frame, command=self.search, text="Search",
               font=("goudy old style", 15),
               bg="#4caf50", fg="white", cursor="hand2")\
            .place(x=410, y=9, width=150, height=30)

        # ---------- title ---------------
        Label(self.root, text="Employee Details",
              font=("goudy old style", 15),
              bg="#0f4d7d", fg="white")\
            .place(x=50, y=100, width=1000)

        # ---------- form fields ----------
        self._create_form_fields()

        # ---------- buttons ----------
        self._create_buttons()

        # ---------- table ----------
        self._create_employee_table()

    def _create_form_fields(self):
        
        #---------- row 1 ----------------
        Label(self.root, text="Emp ID", font=("goudy old style", 15), bg="white").place(x=50, y=150)
        Label(self.root, text="Gender", font=("goudy old style", 15), bg="white").place(x=350, y=150)
        Label(self.root, text="Contact", font=("goudy old style", 15), bg="white").place(x=750, y=150)

        Entry(self.root, textvariable=self.var_emp_id, font=("goudy old style", 15),
              bg="lightyellow").place(x=150, y=150, width=180)

        cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
                                 values=("Select", "Male", "Female", "Other"),
                                 state='readonly', justify=CENTER,
                                 font=("goudy old style", 15))
        cmb_gender.place(x=500, y=150, width=180)
        cmb_gender.current(0)

        Entry(self.root, textvariable=self.var_contact,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=850, y=150, width=180)

        #---------- row 2 ----------------
        Label(self.root, text="Name", font=("goudy old style", 15), bg="white").place(x=50, y=190)
        Label(self.root, text="D.O.B.", font=("goudy old style", 15), bg="white").place(x=350, y=190)
        Label(self.root, text="D.O.J.", font=("goudy old style", 15), bg="white").place(x=750, y=190)

        Entry(self.root, textvariable=self.var_name,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=150, y=190, width=180)

        Entry(self.root, textvariable=self.var_dob,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=500, y=190, width=180)

        Entry(self.root, textvariable=self.var_doj,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=850, y=190, width=180)

        #---------- row 3 ----------------
        Label(self.root, text="Email", font=("goudy old style", 15), bg="white").place(x=50, y=230)
        Label(self.root, text="Password", font=("goudy old style", 15), bg="white").place(x=350, y=230)
        Label(self.root, text="User Type", font=("goudy old style", 15), bg="white").place(x=750, y=230)

        Entry(self.root, textvariable=self.var_email,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=150, y=230, width=180)

        Entry(self.root, textvariable=self.var_pass,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=500, y=230, width=180)

        cmb_utype = ttk.Combobox(self.root, textvariable=self.var_utype,
                                values=("Admin", "Employee"),
                                state='readonly', justify=CENTER,
                                font=("goudy old style", 15))
        cmb_utype.place(x=850, y=230, width=180)
        cmb_utype.current(0)

        #---------- row 4 ----------------
        Label(self.root, text="Address", font=("goudy old style", 15), bg="white").place(x=50, y=270)
        Label(self.root, text="Salary", font=("goudy old style", 15), bg="white").place(x=500, y=270)

        self.txt_address = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_address.place(x=150, y=270, width=300, height=60)

        Entry(self.root, textvariable=self.var_salary,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=600, y=270, width=180)

    def _create_buttons(self):
        Button(self.root, text="Save", command=self.add,
               font=("goudy old style", 15),
               bg="#2196f3", fg="white", cursor="hand2")\
            .place(x=500, y=305, width=110, height=28)

        Button(self.root, text="Update", command=self.update,
               font=("goudy old style", 15),
               bg="#4caf50", fg="white", cursor="hand2")\
            .place(x=620, y=305, width=110, height=28)

        Button(self.root, text="Delete", command=self.delete,
               font=("goudy old style", 15),
               bg="#f44336", fg="white", cursor="hand2")\
            .place(x=740, y=305, width=110, height=28)

        Button(self.root, text="Clear", command=self.clear,
               font=("goudy old style", 15),
               bg="#607d8b", fg="white", cursor="hand2")\
            .place(x=860, y=305, width=110, height=28)

    def _create_employee_table(self):
        emp_frame = Frame(self.root, bd=3, relief=RIDGE)
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        columns = ("eid", "name", "email", "gender", "contact",
                   "dob", "doj", "pass", "utype", "address", "salary", "last_updated")

        self.EmployeeTable = ttk.Treeview(
            emp_frame,
            columns=columns,
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        scrollx.config(command=self.EmployeeTable.xview)
        scrolly.config(command=self.EmployeeTable.yview)

        for col in columns:
            self.EmployeeTable.heading(col, text=col.upper())
            self.EmployeeTable.column(col, width=100)

        self.EmployeeTable["show"] = "headings"
        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>", self.get_data)

    #-----------------------------------------------------------------------------------------------------
    def add(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            return

        try:
            with self.get_connection() as con:
                cur = con.cursor()

                cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
                if cur.fetchone():
                    messagebox.showerror("Error", "This Employee ID is already assigned", parent=self.root)
                    return
                
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                cur.execute(
                    "INSERT INTO employee VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                    self._get_employee_data() + (now,)
                )
                con.commit()

            messagebox.showinfo("Success", "Employee Added Successfully", parent=self.root)
            self.clear()
            self.show()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        try:
            with self.get_connection() as con:
                cur = con.cursor()
                cur.execute("SELECT * FROM employee")
                rows = cur.fetchall()

            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
            for row in rows:
                last_updated = row[11] if len(row) > 11 else ""
                self.EmployeeTable.insert('', END, values=(
                    row[0], row[1], row[2], row[3], row[4],
                    row[5], row[6], row[7], row[8], row[9], row[10], last_updated
                ))

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def _get_employee_data(self):
        return (
            self.var_emp_id.get(),
            self.var_name.get(),
            self.var_email.get(),
            self.var_gender.get(),
            self.var_contact.get(),
            self.var_dob.get(),
            self.var_doj.get(),
            self.var_pass.get(),
            self.var_utype.get(),
            self.txt_address.get('1.0', END),
            self.var_salary.get(),
        )

    def get_data(self, ev):
        selected = self.EmployeeTable.focus()
        values = self.EmployeeTable.item(selected)['values']

        if not values:
            return

        fields = [
            self.var_emp_id, self.var_name, self.var_email,
            self.var_gender, self.var_contact, self.var_dob,
            self.var_doj, self.var_pass, self.var_utype,
            None, self.var_salary
        ]

        for i, var in enumerate(fields):
            if var:
                var.set(values[i])

        self.txt_address.delete('1.0', END)
        self.txt_address.insert(END, values[9])

    def update(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            return

        try:
            with self.get_connection() as con:
                cur = con.cursor()

                cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
                if not cur.fetchone():
                    messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
                    return
                
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                cur.execute("""
                    UPDATE employee SET name=?,email=?,gender=?,contact=?,
                    dob=?,doj=?,pass=?,utype=?,address=?,salary=?, last_updated=? WHERE eid=?
                """, self._get_employee_data()[1:] + (now, self.var_emp_id.get()))

                con.commit()

            messagebox.showinfo("Success", "Employee Updated Successfully", parent=self.root)
            self.show()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def delete(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            return

        try:
            with self.get_connection() as con:
                cur = con.cursor()

                cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
                if not cur.fetchone():
                    messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
                    return

                if messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root):
                    cur.execute("DELETE FROM employee WHERE eid=?", (self.var_emp_id.get(),))
                    con.commit()

            messagebox.showinfo("Delete", "Employee Deleted Successfully", parent=self.root)
            self.clear()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Admin")
        self.txt_address.delete('1.0', END)
        self.var_salary.set("")
        self.var_searchby.set("Select")
        self.var_searchtxt.set("")
        self.show()

    def search(self):
        if self.var_searchby.get() == "Select":
            messagebox.showerror("Error", "Select Search By option", parent=self.root)
            return

        if self.var_searchtxt.get() == "":
            messagebox.showerror("Error", "Search input should be required", parent=self.root)
            return

        try:
            query = f"SELECT * FROM employee WHERE {self.var_searchby.get()} LIKE ?"

            with self.get_connection() as con:
                cur = con.cursor()
                cur.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                rows = cur.fetchall()

            if rows:
                self.EmployeeTable.delete(*self.EmployeeTable.get_children())
                for row in rows:
                    last_updated = row[11] if len(row) > 11 else ""
                    self.EmployeeTable.insert('', END, values=(
                        row[0], row[1], row[2], row[3], row[4],
                        row[5], row[6], row[7], row[8], row[9], row[10], last_updated
                    ))
            else:
                messagebox.showerror("Error", "No record found!!!", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")


if __name__ == "__main__":
    root = Tk()
    obj = employeeClass(root)
    root.mainloop()