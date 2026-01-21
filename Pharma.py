# Pharmacy Management System (MySQL Version)
# Requirements: pip install pillow mysql-connector-python
# Make sure MySQL server is running and database exists

from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector

# -------- LOGIN CREDS --------
USERNAME = "root"
PASSWORD = "1234"

# -------- DB CONFIG --------
DB_USER = "root"
DB_PASS = "1234"
DB_NAME = "pharmacy_db"

# ---------------- LOGIN WINDOW ----------------
class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Login")
        self.root.geometry("400x300+500+200")
        self.root.config(bg="white")

        Label(root, text="Pharmacy Management System",
              font=("Times New Roman", 18, "bold"),
              fg="darkgreen", bg="white").pack(pady=20)

        frame = Frame(root, bg="white")
        frame.pack(pady=20)

        Label(frame, text="Username", font=("Arial", 12), bg="white").grid(row=0, column=0, pady=10, sticky=W)
        self.user_entry = Entry(frame, font=("Arial", 12))
        self.user_entry.grid(row=0, column=1)

        Label(frame, text="Password", font=("Arial", 12), bg="white").grid(row=1, column=0, pady=10, sticky=W)
        self.pass_entry = Entry(frame, font=("Arial", 12), show="*")
        self.pass_entry.grid(row=1, column=1)

        Button(root, text="Login", width=15, font=("Arial", 11, "bold"),
               command=self.login).pack(pady=20)

    def login(self):
        if self.user_entry.get() == USERNAME and self.pass_entry.get() == PASSWORD:
            Dashboard(Toplevel(self.root))
        else:
            messagebox.showerror("Error", "Invalid Username or Password")


# ---------------- DASHBOARD ----------------
class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Dashboard")
        self.root.geometry("1200x650+80+40")
        self.root.config(bg="#F8FBFF")
        self.init_db()

        title = Label(self.root, text=" Pharmacy Management System",
                      font=("Times New Roman", 35, "bold"),
                      bg="skyblue", fg="darkgreen", bd=10, relief=RIDGE, anchor="w",padx= 300)
        title.pack(side=TOP, fill=X)

        # ---------- Left Panel ----------
        left = Frame(self.root, bd=2, relief=RIDGE, bg="#f0f0f0")
        left.place(x=10, y=100, width=200, height=620)

        btn_cfg = dict(width=18, font=("Arial", 11, "bold"), bd=2)
        Button(left, text="Add Medicine", command=self.show_add, **btn_cfg).pack(pady=10)
        Button(left, text="View Medicines", command=self.show_view, **btn_cfg).pack(pady=10)
        Button(left, text="Update Medicine", command=self.show_update, **btn_cfg).pack(pady=10)
        Button(left, text="Delete Medicine", command=self.show_delete, **btn_cfg).pack(pady=10)
        Button(left, text="Billing", command=self.show_billing, **btn_cfg).pack(pady=10)
        Button(left, text="Logout", command=self.logout, **btn_cfg).pack(pady=10)

        # ---------- Main Area ----------
        self.main = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        self.main.place(x=220, y=100, width=1300, height=620)
        self.show_home()

    # ---------- DB ----------
    def get_server_conn(self):
        return mysql.connector.connect(host="localhost", user=DB_USER, password=DB_PASS)

    def get_db_conn(self):
        return mysql.connector.connect(host="localhost", user=DB_USER, password=DB_PASS, database=DB_NAME)

    def init_db(self):
        conn = self.get_server_conn()
        cur = conn.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cur.execute(f"USE {DB_NAME}")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS medicines(
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                company VARCHAR(100),
                batch VARCHAR(50),
                expiry VARCHAR(20),
                price DECIMAL(10,2),
                qty INT,
                uses TEXT,
                precaution TEXT
            )
        """)
        conn.commit()
        conn.close()

    # ---------- Utility ----------
    def clear_main(self):
        for w in self.main.winfo_children():
            w.destroy()

    def show_home(self):
        self.clear_main()
        Label(self.main, text="Welcome to Pharmacy Management System",
              font=("Arial", 20, "bold"), bg="white").pack(pady=200)

    # ---------- ADD MEDICINE ----------
    def show_add(self):
        self.clear_main()
        vars_ = {k: StringVar() for k in ["name", "company", "batch", "expiry", "price", "qty"]}

        left = Frame(self.main)
        left.pack(side=LEFT, fill=BOTH, expand=1, padx=10, pady=10)

        right = Frame(self.main)
        right.pack(side=RIGHT, fill=BOTH, expand=1, padx=10, pady=10)

        form = LabelFrame(left, text="Add Medicine", font=("Arial", 12, "bold"))
        form.pack(fill=BOTH, expand=1)

        fields = [("Name", "name"), ("Company", "company"), ("Batch", "batch"),
                  ("Expiry", "expiry"), ("Price", "price"), ("Quantity", "qty")]

        for i, (t, k) in enumerate(fields):
            Label(form, text=t, font=("Arial", 11)).grid(row=i, column=0, padx=10, pady=10, sticky=W)
            Entry(form, textvariable=vars_[k], font=("Arial", 11), width=30).grid(row=i, column=1, padx=10)

        info = LabelFrame(right, text="Uses & Precaution", font=("Arial", 12, "bold"))
        info.pack(fill=BOTH, expand=1)

        Label(info, text="Uses", font=("Arial", 11)).pack(anchor=W, padx=10)
        uses_txt = Text(info, height=6)
        uses_txt.pack(fill=X, padx=10, pady=5)

        Label(info, text="Precaution", font=("Arial", 11)).pack(anchor=W, padx=10)
        pre_txt = Text(info, height=6)
        pre_txt.pack(fill=X, padx=10, pady=5)

        def save():
            if vars_["name"].get() == "":
                messagebox.showerror("Error", "Name required")
                return
            conn = self.get_db_conn()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO medicines(name,company,batch,expiry,price,qty,uses,precaution)
                VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
            """, (vars_["name"].get(), vars_["company"].get(), vars_["batch"].get(),
                  vars_["expiry"].get(), vars_["price"].get(), vars_["qty"].get(),
                  uses_txt.get("1.0", END), pre_txt.get("1.0", END)))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Medicine Added")
            for v in vars_.values(): v.set("")
            uses_txt.delete("1.0", END)
            pre_txt.delete("1.0", END)

        Button(form, text="Save", font=("Arial", 11, "bold"),
               width=15, command=save).grid(row=len(fields), column=1, pady=20)

    # ---------- VIEW ----------
    def show_view(self):
        self.clear_main()
        frame = Frame(self.main)
        frame.pack(fill=BOTH, expand=1, padx=10, pady=10)

        cols = ("id", "name", "company", "batch", "expiry", "price", "qty", "uses", "precaution")
        table = ttk.Treeview(frame, columns=cols, show="headings")
        for c in cols:
            table.heading(c, text=c.capitalize())
            table.column(c, width=120)


        table.pack(fill=BOTH, expand=1)

        conn = self.get_db_conn()
        cur = conn.cursor()
        cur.execute("SELECT * FROM medicines")
        for r in cur.fetchall():
            table.insert("", END, values=r)
        conn.close()

        # ---------- MULTILINE POPUP FOR USES & PRECAUTION ----------
        def show_details(event):
            item = table.focus()
            if not item:
                return

            data = table.item(item, "values")

            top = Toplevel(self.root)
            top.title("Medicine Details")
            top.geometry("600x400")
            top.config(bg="white")

            Label(top, text="Uses", font=("Arial", 12, "bold"), bg="white").pack(anchor=W, padx=10, pady=5)
            uses_txt = Text(top, height=6, wrap=WORD)
            uses_txt.pack(fill=X, padx=10)
            uses_txt.insert(END, data[7])
            uses_txt.config(state=DISABLED)

            Label(top, text="Precaution", font=("Arial", 12, "bold"), bg="white").pack(anchor=W, padx=10, pady=5)
            pre_txt = Text(top, height=6, wrap=WORD)
            pre_txt.pack(fill=X, padx=10)
            pre_txt.insert(END, data[8])
            pre_txt.config(state=DISABLED)

        table.bind("<Double-1>", show_details)


    # ---------- UPDATE ----------
    def show_update(self):
        self.clear_main()
        vars_ = {k: StringVar() for k in ["id", "name", "company", "batch", "expiry", "price", "qty"]}

        left = Frame(self.main)
        left.pack(side=LEFT, fill=BOTH, expand=1, padx=10, pady=10)

        right = Frame(self.main)
        right.pack(side=RIGHT, fill=BOTH, expand=1, padx=10, pady=10)

        form = LabelFrame(left, text="Update Medicine", font=("Arial", 12, "bold"))
        form.pack(fill=BOTH, expand=1)

        fields = [("ID", "id"), ("Name", "name"), ("Company", "company"), ("Batch", "batch"),
                  ("Expiry", "expiry"), ("Price", "price"), ("Quantity", "qty")]

        for i, (t, k) in enumerate(fields):
            Label(form, text=t, font=("Arial", 11)).grid(row=i, column=0, padx=10, pady=10, sticky=W)
            Entry(form, textvariable=vars_[k], font=("Arial", 11), width=30).grid(row=i, column=1, padx=10)

        info = LabelFrame(right, text="Uses & Precaution", font=("Arial", 12, "bold"))
        info.pack(fill=BOTH, expand=1)

        uses_txt = Text(info, height=6)
        uses_txt.pack(fill=X, padx=10, pady=5)
        pre_txt = Text(info, height=6)
        pre_txt.pack(fill=X, padx=10, pady=5)

        def load():
            conn = self.get_db_conn()
            cur = conn.cursor()
            cur.execute("SELECT * FROM medicines WHERE id=%s", (vars_["id"].get(),))
            r = cur.fetchone()
            conn.close()
            if r:
                vars_["name"].set(r[1]); vars_["company"].set(r[2])
                vars_["batch"].set(r[3]); vars_["expiry"].set(r[4])
                vars_["price"].set(r[5]); vars_["qty"].set(r[6])
                uses_txt.delete("1.0", END); uses_txt.insert(END, r[7])
                pre_txt.delete("1.0", END); pre_txt.insert(END, r[8])

        def update():
            conn = self.get_db_conn()
            cur = conn.cursor()
            cur.execute("""
                UPDATE medicines SET name=%s,company=%s,batch=%s,expiry=%s,
                price=%s,qty=%s,uses=%s,precaution=%s WHERE id=%s 
            """, (vars_["name"].get(), vars_["company"].get(), vars_["batch"].get(),
                  vars_["expiry"].get(), vars_["price"].get(), vars_["qty"].get(),
                  uses_txt.get("1.0", END), pre_txt.get("1.0", END), vars_["id"].get()))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Updated")

        Button(form, text="Load", command=load).grid(row=0, column=2, padx=5)
        Button(form, text="Update", command=update).grid(row=len(fields), column=1, pady=20)

    # ---------- DELETE ----------
    def show_delete(self):
        self.clear_main()
        var = StringVar()
        form = LabelFrame(self.main, text="Delete Medicine", font=("Arial", 20, "bold"))
        form.pack(padx=50, pady=50)

        Entry(form, textvariable=var).grid(row=0, column=1, padx=10)
        Label(form, text="ID").grid(row=0, column=0)

        def delete():
            conn = self.get_db_conn()
            cur = conn.cursor()
            cur.execute("DELETE FROM medicines WHERE id=%s", (var.get(),))
            conn.commit()
            conn.close()
            messagebox.showinfo("Deleted", "Medicine Removed")

        Button(form, text="Delete", command=delete).grid(row=1, column=1, pady=10)

    # ---------- BILLING ----------
    def show_billing(self):
        self.clear_main()

        Label(self.main, text="Billing Module", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

        frame = Frame(self.main, bd=2, relief=RIDGE, bg="white")
        frame.pack(fill=BOTH, expand=1, padx=10, pady=10)

        # ----------- Left: Bill Entry -----------
        left = Frame(frame, bd=2, relief=RIDGE, bg="white")
        left.pack(side=LEFT, fill=Y, padx=10, pady=10)

        Label(left, text="Medicine ID", font=("Arial", 11), bg="white").grid(row=0, column=0, pady=5)
        med_id_var = StringVar()
        Entry(left, textvariable=med_id_var, font=("Arial", 11), width=10).grid(row=0, column=1, pady=5)

        Label(left, text="Quantity", font=("Arial", 11), bg="white").grid(row=1, column=0, pady=5)
        qty_var = StringVar()
        Entry(left, textvariable=qty_var, font=("Arial", 11), width=10).grid(row=1, column=1, pady=5)

        bill_items = []

        def add_to_bill():
            if med_id_var.get() == "" and qty_var.get() == "":
                messagebox.showerror("Error", "Enter ID and Quantity")
                return

            qty = int(qty_var.get())

            # Quantity must be greater than 0
            if qty <= 0:
                messagebox.showerror("Error", "Quantity must be greater than 0")
                return

            conn = self.get_db_conn()
            cur = conn.cursor()
            cur.execute(
                "SELECT name, price, qty FROM medicines WHERE id=%s",
                (med_id_var.get(),)
            )
            r = cur.fetchone()
            conn.close()

            if not r:
                messagebox.showerror("Error", "Medicine Not Found")
                return

            name, price, stock = r

            # Stock must not be negative
            if stock < 0:
                messagebox.showerror("Error", "Invalid stock in database")
                return

            # Price must be greater than 0
            if float(price) <= 0:
                messagebox.showerror("Error", "Invalid price for this medicine")
                return

            # Quantity must not exceed stock
            if qty > stock:
                messagebox.showerror("Error", f"Only {stock} in stock")
                return

            total_price = float(price) * qty
            bill_items.append([med_id_var.get(), name, qty, price, total_price])
            update_bill_text()
            med_id_var.set("")
            qty_var.set("")

        Button(
            left,
            text="Add",
            font=("Arial", 11, "bold"),
            width=12,
            command=add_to_bill
        ).grid(row=2, column=0, columnspan=2, pady=10)

        # ----------- Right: Bill Display -----------
        right = Frame(frame, bd=2, relief=RIDGE, bg="white")
        right.pack(side=RIGHT, fill=BOTH, expand=1, padx=10, pady=10)

        bill_txt = Text(right, bg="lightyellow", font=("Arial", 11))
        bill_txt.pack(fill=BOTH, expand=1)

        total_var = DoubleVar()

        def update_bill_text():
            bill_txt.delete("1.0", END)
            bill_txt.insert(END, "ID\tName\tQty\tPrice\tTotal\n")
            bill_txt.insert(END, "-" * 50 + "\n")
            total = 0
            for item in bill_items:
                bill_txt.insert(END, f"{item[0]}\t{item[1]}\t{item[2]}\t{item[3]}\t{item[4]}\n")
                total += item[4]
            bill_txt.insert(END, "-" * 50 + "\n")
            bill_txt.insert(END, f"Grand Total: {total}\n")
            total_var.set(total)

        def finalize_bill():
            if not bill_items:
                messagebox.showerror("Error", "No items in bill")
                return
            conn = self.get_db_conn()
            cur = conn.cursor()
            # Update stock
            for item in bill_items:
                cur.execute("UPDATE medicines SET qty=qty-%s WHERE id=%s", (item[2], item[0]))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Bill finalized! Total: {total_var.get()}")
            bill_items.clear()
            update_bill_text()

        Button(self.main, text="Finalize & Save Bill", font=("Arial", 12, "bold"), bg="green", fg="white",
               command=finalize_bill).pack(pady=10)

    def logout(self):
        if messagebox.askyesno("Confirm Logout", "Are you sure you want to logout?"):
            self.root.destroy()


def main():
    root = Tk()
    LoginWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()



