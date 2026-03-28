from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
import time
import os
import tempfile

from db import get_connection


class billClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+110+80")
        self.root.resizable(False, False)
        self.root.config(bg="white")

        self.cart_list = []
        self.chk_print = 0

        #------------- title --------------
        self.icon_title = PhotoImage(file="images/logo1.png")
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

        #------------ logout button -----------
        Button(
            self.root,
            text="Logout",
            font=("times new roman", 15, "bold"),
            bg="yellow",
            cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        #------------ clock -----------------
        self.lbl_clock = Label(
            self.root,
            text="Welcome to Inventory Management System\t\t Date: DD:MM:YYYY\t\t Time: HH:MM:SS",
            font=("times new roman", 15),
            bg="#4d636d",
            fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        #-------------- product frame -----------------
        self.setup_product_frame()

        #-------------- customer frame ---------------
        self.setup_customer_frame()

        #-------------- calculator + cart -------------
        self.setup_calculator_cart()

        #-------------- add cart widgets -------------
        self.setup_cart_widgets()

        #------------------- billing area -------------------
        self.setup_bill_area()

        #------------------- billing buttons -----------------------
        self.setup_bill_buttons()

        self.show()
        self.update_date_time()


    # ------------------ UI SETUP METHODS ------------------
    def setup_product_frame(self):
        ProductFrame1 = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        ProductFrame1.place(x=6, y=110, width=410, height=550)

        Label(ProductFrame1, text="All Products",
              font=("goudy old style", 20, "bold"),
              bg="#262626", fg="white").pack(side=TOP, fill=X)

        self.var_search = StringVar()

        ProductFrame2 = Frame(ProductFrame1, bd=2, relief=RIDGE, bg="white")
        ProductFrame2.place(x=2, y=42, width=398, height=90)

        Label(ProductFrame2, text="Search Product | By Name",
              font=("times new roman", 15, "bold"),
              bg="white", fg="green").place(x=2, y=5)

        Label(ProductFrame2, text="Product Name",
              font=("times new roman", 15, "bold"),
              bg="white").place(x=2, y=45)

        Entry(ProductFrame2, textvariable=self.var_search,
              font=("times new roman", 15),
              bg="lightyellow").place(x=128, y=47, width=150, height=22)

        Button(ProductFrame2, text="Search", command=self.search,
               font=("goudy old style", 15),
               bg="#2196f3", fg="white",
               cursor="hand2").place(x=285, y=45, width=100, height=25)

        Button(ProductFrame2, text="Show All", command=self.show,
               font=("goudy old style", 15),
               bg="#083531", fg="white",
               cursor="hand2").place(x=285, y=10, width=100, height=25)

        # product table
        self.product_Table = self.create_table(
            ProductFrame1,
            ("pid", "name", "price", "qty", "status"),
            [40, 100, 100, 40, 90],
            y=140,
            w=398,
            h=375
        )

        self.product_Table.bind("<ButtonRelease-1>", self.get_data)

        Label(ProductFrame1,
              text="Note: 'Enter 0 Quantity to remove product from the Cart'",
              font=("goudy old style", 12),
              anchor="w", bg="white", fg="red").pack(side=BOTTOM, fill=X)

    def setup_customer_frame(self):
        self.var_cname = StringVar()
        self.var_contact = StringVar()

        CustomerFrame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        CustomerFrame.place(x=420, y=110, width=530, height=70)

        Label(CustomerFrame, text="Customer Details",
              font=("goudy old style", 15),
              bg="lightgray").pack(side=TOP, fill=X)

        Label(CustomerFrame, text="Name",
              font=("times new roman", 15),
              bg="white").place(x=5, y=35)

        Entry(CustomerFrame, textvariable=self.var_cname,
              font=("times new roman", 13),
              bg="lightyellow").place(x=80, y=35, width=180)

        Label(CustomerFrame, text="Contact No.",
              font=("times new roman", 15),
              bg="white").place(x=270, y=35)

        Entry(CustomerFrame, textvariable=self.var_contact,
              font=("times new roman", 15),
              bg="lightyellow").place(x=380, y=35, width=140)

    def setup_calculator_cart(self):
        Cal_Cart_Frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        Cal_Cart_Frame.place(x=420, y=190, width=530, height=360)

        self.setup_calculator(Cal_Cart_Frame)
        self.setup_cart(Cal_Cart_Frame)

    def setup_calculator(self, parent):
        self.var_cal_input = StringVar()

        Cal_Frame = Frame(parent, bd=9, relief=RIDGE, bg="white")
        Cal_Frame.place(x=5, y=10, width=268, height=340)

        Entry(Cal_Frame, textvariable=self.var_cal_input,
              font=('arial', 15, 'bold'),
              width=21, bd=10, relief=GROOVE,
              state='readonly', justify=RIGHT).grid(row=0, columnspan=4)

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3),
            ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('/', 4, 3),
        ]

        for (text, r, c) in buttons:
            cmd = self.get_input if text not in ['C', '='] else (
                self.clear_cal if text == 'C' else self.perform_cal
            )
            Button(
                Cal_Frame,
                text=text,
                font=('arial', 15, 'bold'),
                command=lambda t=text: cmd(t) if text not in ['C', '='] else cmd(),
                bd=5, width=4, pady=10,
                cursor="hand2"
            ).grid(row=r, column=c)

    def setup_cart(self, parent):
        Cart_Frame = Frame(parent, bd=3, relief=RIDGE)
        Cart_Frame.place(x=280, y=8, width=245, height=342)

        self.cartTitle = Label(
            Cart_Frame,
            text="Cart \t Total Products: [0]",
            font=("goudy old style", 15),
            bg="lightgray"
        )
        self.cartTitle.pack(side=TOP, fill=X)

        self.CartTable = self.create_table(
            Cart_Frame,
            ("pid", "name", "price", "qty"),
            [40, 100, 90, 30],
            x=0,
            y=0,
            w=245,
            h=300
        )

        self.CartTable.bind("<ButtonRelease-1>", self.get_data_cart)

    def setup_cart_widgets(self):
        self.var_pid = StringVar()
        self.var_pname = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_stock = StringVar()

        frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        frame.place(x=420, y=550, width=530, height=110)

        Label(frame, text="Product Name",
              font=("times new roman", 15),
              bg="white").place(x=5, y=5)

        Entry(frame, textvariable=self.var_pname,
              font=("times new roman", 15),
              bg="lightyellow",
              state='readonly').place(x=5, y=35, width=190)

        Label(frame, text="Price Per Qty",
              font=("times new roman", 15),
              bg="white").place(x=230, y=5)

        Entry(frame, textvariable=self.var_price,
              font=("times new roman", 15),
              bg="lightyellow",
              state='readonly').place(x=230, y=35, width=150)

        Label(frame, text="Quantity",
              font=("times new roman", 15),
              bg="white").place(x=390, y=5)

        Entry(frame, textvariable=self.var_qty,
              font=("times new roman", 15),
              bg="lightyellow").place(x=390, y=35, width=120)

        self.lbl_inStock = Label(frame, text="In Stock",
                                 font=("times new roman", 15),
                                 bg="white")
        self.lbl_inStock.place(x=5, y=70)

        Button(frame, text="Clear",
               command=self.clear_cart,
               font=("times new roman", 15, "bold"),
               bg="lightgray",
               cursor="hand2").place(x=180, y=70, width=150, height=30)

        Button(frame, text="Add | Update",
               command=self.add_update_cart,
               font=("times new roman", 15, "bold"),
               bg="orange",
               cursor="hand2").place(x=340, y=70, width=180, height=30)

    def setup_bill_area(self):
        billFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        billFrame.place(x=953, y=110, width=400, height=410)

        Label(billFrame, text="Customer Bill Area",
              font=("goudy old style", 20, "bold"),
              bg="#262626", fg="white").pack(side=TOP, fill=X)

        self.txt_bill_area = Text(billFrame)
        self.txt_bill_area.pack(fill=BOTH, expand=1)

    def setup_bill_buttons(self):
        frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        frame.place(x=953, y=520, width=400, height=140)

        self.lbl_amnt = Label(frame, text="Bill Amount\n[0]",
                             font=("goudy old style", 15, "bold"),
                             bg="#3f51b5", fg="white")
        self.lbl_amnt.place(x=2, y=5, width=120, height=70)

        self.lbl_discount = Label(frame, text="Discount\n[5%]",
                                 font=("goudy old style", 15, "bold"),
                                 bg="#8bc34a", fg="white")
        self.lbl_discount.place(x=124, y=5, width=120, height=70)

        self.lbl_net_pay = Label(frame, text="Net Pay\n[0]",
                                font=("goudy old style", 15, "bold"),
                                bg="#607d8b", fg="white")
        self.lbl_net_pay.place(x=246, y=5, width=160, height=70)

        Button(frame, text="Print", command=self.print_bill,
               font=("goudy old style", 15, "bold"),
               bg="lightgreen", fg="white").place(x=2, y=80, width=120, height=50)

        Button(frame, text="Clear All", command=self.clear_all,
               font=("goudy old style", 15, "bold"),
               bg="gray", fg="white").place(x=124, y=80, width=120, height=50)

        Button(frame, text="Generate Bill", command=self.generate_bill,
               font=("goudy old style", 15, "bold"),
               bg="#009688", fg="white").place(x=246, y=80, width=160, height=50)


    # ------------------ HELPER METHODS ------------------
    def create_table(self, parent, columns, widths, x=2, y=0, w=398, h=375):
        frame = Frame(parent, bd=3, relief=RIDGE)
        frame.place(x=x, y=y, width=w, height=h)

        scrollx = Scrollbar(frame, orient=HORIZONTAL)
        scrolly = Scrollbar(frame, orient=VERTICAL)

        tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings",
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)

        scrollx.config(command=tree.xview)
        scrolly.config(command=tree.yview)

        for col, width in zip(columns, widths):
            tree.heading(col, text=col.capitalize())
            tree.column(col, width=width)

        tree.pack(fill=BOTH, expand=1)
        return tree

    def execute_query(self, query, params=(), fetch=False):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute(query, params)
            data = cur.fetchall() if fetch else None
            con.commit()
            return data
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")
        finally:
            con.close()


    # ------------------ FUNCTIONS ------------------
    def get_input(self, num):
        self.var_cal_input.set(self.var_cal_input.get() + str(num))

    def clear_cal(self):
        self.var_cal_input.set('')

    def perform_cal(self):
        self.var_cal_input.set(eval(self.var_cal_input.get()))

    def show(self):
        rows = self.execute_query(
            "select pid,name,price,qty,status from product where status='Active'",
            fetch=True
        )
        self.product_Table.delete(*self.product_Table.get_children())
        for row in rows or []:
            self.product_Table.insert('', END, values=row)

    def search(self):
        if self.var_search.get() == "":
            messagebox.showerror("Error", "Search input should be required", parent=self.root)
            return

        rows = self.execute_query(
            "select pid,name,price,qty,status from product where name LIKE ?",
            ('%' + self.var_search.get() + '%',),
            fetch=True
        )

        if rows:
            self.product_Table.delete(*self.product_Table.get_children())
            for row in rows:
                self.product_Table.insert('', END, values=row)
        else:
            messagebox.showerror("Error", "No record found!!!", parent=self.root)

    def get_data(self, ev):
        f = self.product_Table.focus()
        row = self.product_Table.item(f)['values']
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.lbl_inStock.config(text=f"In Stock [{row[3]}]")
        self.var_stock.set(row[3])
        self.var_qty.set('1')

    def get_data_cart(self, ev):
        f = self.CartTable.focus()
        row = self.CartTable.item(f)['values']
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.var_qty.set(row[3])
        self.lbl_inStock.config(text=f"In Stock [{row[4]}]")
        self.var_stock.set(row[4])

    def add_update_cart(self):
        if self.var_pid.get()=="":
            messagebox.showerror("Error","Please select product from the list",parent=self.root)
        elif self.var_qty.get()=="":
            messagebox.showerror("Error","Quantity is required",parent=self.root)
        elif int(self.var_qty.get())>int(self.var_stock.get()):
            messagebox.showerror("Error","Invalid Quantity",parent=self.root)
        else:
            #price_cal=int(self.var_qty.get())*float(self.var_price.get())
            #price_cal=float(price_cal)
            price_cal=self.var_price.get()
            cart_data=[self.var_pid.get(),self.var_pname.get(),price_cal,self.var_qty.get(),self.var_stock.get()]
           
            #---------- update cart --------------
            present="no"
            index_=0
            for row in self.cart_list:
                if self.var_pid.get()==row[0]:
                    present="yes"
                    break
                index_+=1
            if present=="yes":
                op=messagebox.askyesno("Confirm","Product already present\nDo you want to Update|Remove from the Cart List",parent=self.root)
                if op==True:
                    if self.var_qty.get()=="0":
                        self.cart_list.pop(index_)
                    else:
                        #self.cart_list[index_][2]=price_cal
                        self.cart_list[index_][3]=self.var_qty.get()
            else:
                self.cart_list.append(cart_data)
            self.show_cart()
            self.bill_update()

    def bill_update(self):
        self.bill_amnt=0
        self.net_pay=0
        self.discount=0
        for row in self.cart_list:
            self.bill_amnt=self.bill_amnt+(float(row[2])*int(row[3]))
        self.discount=(self.bill_amnt*5)/100
        self.net_pay=self.bill_amnt-self.discount
        self.lbl_amnt.config(text=f"Bill Amnt\n{str(self.bill_amnt)}")
        self.lbl_net_pay.config(text=f"Net Pay\n{str(self.net_pay)}")
        self.cartTitle.config(text=f"Cart \t Total Products: [{str(len(self.cart_list))}]")

    def show_cart(self):
        try:
            self.CartTable.delete(*self.CartTable.get_children())
            for row in self.cart_list:
                self.CartTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}")

    def generate_bill(self):
        if self.var_cname.get()=="" or self.var_contact.get()=="":
            messagebox.showerror("Error",f"Customer Details are required",parent=self.root)
        elif len(self.cart_list)==0:
            messagebox.showerror("Error",f"Please Add product to the Cart!!!",parent=self.root)
        else:
            #--------- bill top -----------------
            self.bill_top()
            
            #--------- bill middle --------------
            self.bill_middle()
            
            #--------- bill bottom --------------
            self.bill_bottom()

            fp=open(f'bill/{str(self.invoice)}.txt','w')
            fp.write(self.txt_bill_area.get('1.0',END))
            fp.close()
            messagebox.showinfo("Saved","Bill has been generated",parent=self.root)
            self.chk_print=1

    def bill_top(self):
        self.invoice=int(time.strftime("%H%M%S"))+int(time.strftime("%d%m%Y"))
        bill_top_temp=f'''
\t\tXYZ-Inventory
\t Phone No. 9899459288 , Delhi-110053
{str("="*46)}
 Customer Name: {self.var_cname.get()}
 Ph. no. : {self.var_contact.get()}
 Bill No. {str(self.invoice)}\t\t\tDate: {str(time.strftime("%d/%m/%Y"))}
{str("="*46)}
 Product Name\t\t\tQTY\tPrice
{str("="*46)}
'''
        self.txt_bill_area.delete('1.0',END)
        self.txt_bill_area.insert('1.0',bill_top_temp)

    def bill_bottom(self):
        bill_bottom_temp=f'''
{str("="*46)}
 Bill Amount\t\t\t\tRs.{self.bill_amnt}
 Discount\t\t\t\tRs.{self.discount}
 Net Pay\t\t\t\tRs.{self.net_pay}
{str("="*46)}\n
'''
        self.txt_bill_area.insert(END,bill_bottom_temp)

    def bill_middle(self):
        con = get_connection()
        cur = con.cursor()
        try:
            for row in self.cart_list:
                pid=row[0]
                name=row[1]
                qty=int(row[4])-int(row[3])
                if int(row[3])==int(row[4]):
                    status="Inactive"
                if int(row[3])!=int(row[4]):
                    status="Active"
                price=float(row[2])*int(row[3])
                price=str(price)
                self.txt_bill_area.insert(END,"\n "+name+"\t\t\t"+row[3]+"\tRs."+price)
                
                #------------- update qty in product table --------------
                cur.execute("update product set qty=?,status=? where pid=?",(
                    qty,
                    status,
                    pid
                ))
                con.commit()
            con.close()
            self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

    def clear_cart(self):
        self.var_pid.set("")
        self.var_pname.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.lbl_inStock.config(text=f"In Stock")
        self.var_stock.set("")

    def clear_all(self):
        del self.cart_list[:]
        self.clear_cart()
        self.show()
        self.show_cart()
        self.var_cname.set("")
        self.var_contact.set("")
        self.chk_print=0
        self.txt_bill_area.delete('1.0',END)
        self.cartTitle.config(text=f"Cart \t Total Products: [0]")
        self.var_search.set("")
        
    def update_date_time(self):
        time_=time.strftime("%I:%M:%S")
        date_=time.strftime("%d-%m-%Y")
        self.lbl_clock.config(text=f"Welcome to Inventory Management System\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
        self.lbl_clock.after(200,self.update_date_time)

    def print_bill(self):
        if self.chk_print==1:
            messagebox.showinfo("Print","Please wait while printing",parent=self.root)
            new_file=tempfile.mktemp('.txt')
            open(new_file,'w').write(self.txt_bill_area.get('1.0',END))
            os.startfile(new_file,'print')
        else:
            messagebox.showinfo("Print","Please generate bill to print the receipt",parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = billClass(root)
    root.mainloop()