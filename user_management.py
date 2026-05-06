from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

class UserManagementClass:
    def __init__(self, root):
        self.root = root
        self.root.title("User Management - SRMS")
        self.root.geometry("800x600+200+100")
        self.root.config(background="white")
        self.root.focus_force()

        title = Label(self.root, text="User Management", padx=10, compound=LEFT, 
                     font=("goudy old style", 20, "bold"), bg="#033054", fg="white")
        title.place(x=10, y=15, width=780, height=35)

        self.var_username = StringVar()
        self.var_password = StringVar()
        self.var_role = StringVar()
        self.var_search = StringVar()

        lbl_username = Label(self.root, text="Username:", font=("goudy old style", 15, 'bold'), bg='white').place(x=10, y=60)
        lbl_password = Label(self.root, text="Password:", font=("goudy old style", 15, 'bold'), bg='white').place(x=10, y=100)
        lbl_role = Label(self.root, text="Role:", font=("goudy old style", 15, 'bold'), bg='white').place(x=10, y=140)

        txt_username = Entry(self.root, textvariable=self.var_username, font=("goudy old style", 15, 'bold'), bg='lightyellow')
        txt_username.place(x=150, y=60, width=200)
        
        txt_password = Entry(self.root, textvariable=self.var_password, font=("goudy old style", 15, 'bold'), bg='lightyellow', show="*")
        txt_password.place(x=150, y=100, width=200)
        
        self.txt_role = ttk.Combobox(self.root, textvariable=self.var_role, values=("teacher", "student"), 
                                    font=("goudy old style", 15, 'bold'), state="readonly", justify=CENTER)
        self.txt_role.place(x=150, y=140, width=200)
        self.txt_role.set("teacher")

        btn_add = Button(self.root, text="Add User", font=("goudy old style", 15, 'bold'), 
                        bg="#2196f3", fg="white", cursor="hand2", command=self.add_user)
        btn_add.place(x=150, y=180, width=110, height=40)
        
        btn_update = Button(self.root, text="Update", font=("goudy old style", 15, 'bold'), 
                           bg="#4caf50", fg="white", cursor="hand2", command=self.update_user)
        btn_update.place(x=270, y=180, width=110, height=40)
        
        btn_delete = Button(self.root, text="Delete", font=("goudy old style", 15, 'bold'), 
                           bg="#f44336", fg="white", cursor="hand2", command=self.delete_user)
        btn_delete.place(x=390, y=180, width=110, height=40)
        
        btn_clear = Button(self.root, text="Clear", font=("goudy old style", 15, 'bold'), 
                          bg="#607d8d", fg="white", cursor="hand2", command=self.clear)
        btn_clear.place(x=510, y=180, width=110, height=40)

        lbl_search = Label(self.root, text="Search Username:", font=("goudy old style", 15, 'bold'), bg='white').place(x=400, y=60)
        txt_search = Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15, 'bold'), bg='lightyellow')
        txt_search.place(x=550, y=60, width=150)
        
        btn_search = Button(self.root, text="Search", font=("goudy old style", 15, 'bold'), 
                           bg='#03a9f4', fg='white', cursor="hand2", command=self.search_user)
        btn_search.place(x=710, y=60, width=80, height=28)

        self.user_frame = Frame(self.root, bd=2, relief=RIDGE)
        self.user_frame.place(x=10, y=240, width=780, height=340)

        scrolly = Scrollbar(self.user_frame, orient=VERTICAL)
        scrollx = Scrollbar(self.user_frame, orient=HORIZONTAL)

        self.usertable = ttk.Treeview(self.user_frame, columns=("id", "username", "role", "created_date"), 
                                     xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.usertable.xview)
        scrolly.config(command=self.usertable.yview)
        
        self.usertable.heading("id", text="ID")
        self.usertable.heading("username", text="Username")
        self.usertable.heading("role", text="Role")
        self.usertable.heading("created_date", text="Created Date")
        
        self.usertable["show"] = "headings"
        self.usertable.column("id", width=100)
        self.usertable.column("username", width=200)
        self.usertable.column("role", width=150)
        self.usertable.column("created_date", width=200)
        
        self.usertable.pack(fill=BOTH, expand=1)
        self.usertable.bind("<ButtonRelease-1>", self.get_data)
        
        self.show()

    def _apply_hover(self, widget, normal_bg, hover_bg):
        try:
            def on_enter(e):
                widget.config(bg=hover_bg)
            def on_leave(e):
                widget.config(bg=normal_bg)
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
        except Exception:
            pass

    def add_user(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_username.get() == "" or self.var_password.get() == "":
                messagebox.showerror("Error", "Username and Password are required!", parent=self.root)
                return
            
            
            cur.execute("SELECT * FROM users WHERE username=?", (self.var_username.get(),))
            row = cur.fetchone()
            if row is not None:
                messagebox.showerror("Error", "Username already exists!", parent=self.root)
                return
            
            
            cur.execute("INSERT INTO users (username, password, role, created_date) VALUES (?, ?, ?, ?)",
                       (self.var_username.get(), self.var_password.get(), self.var_role.get(), 
                        datetime.now().strftime("%Y-%m-%d")))
            con.commit()
            messagebox.showinfo("Success", "User added successfully!", parent=self.root)
            self.show()
            self.clear()
            
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def update_user(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_username.get() == "":
                messagebox.showerror("Error", "Please select user to update!", parent=self.root)
                return
            
            # Update user
            cur.execute("UPDATE users SET password=?, role=? WHERE username=?",
                       (self.var_password.get(), self.var_role.get(), self.var_username.get()))
            con.commit()
            messagebox.showinfo("Success", "User updated successfully!", parent=self.root)
            self.show()
            self.clear()
            
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def delete_user(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_username.get() == "":
                messagebox.showerror("Error", "Please select user to delete!", parent=self.root)
                return
            
            # Prevent deletion of admin user
            if self.var_username.get() == "admin":
                messagebox.showerror("Error", "Cannot delete admin user!", parent=self.root)
                return
            
            # Confirm deletion
            op = messagebox.askyesno("Confirm", "Are you sure you want to delete this user?", parent=self.root)
            if op:
                cur.execute("DELETE FROM users WHERE username=?", (self.var_username.get(),))
                con.commit()
                messagebox.showinfo("Success", "User deleted successfully!", parent=self.root)
                self.show()
                self.clear()
                
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def search_user(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_search.get() == "":
                self.show()
                return
            
            cur.execute("SELECT * FROM users WHERE username LIKE ?", (f"%{self.var_search.get()}%",))
            rows = cur.fetchall()
            self.usertable.delete(*self.usertable.get_children())
            for row in rows:
                display_row = (row[0], row[1], row[3], row[4])
                self.usertable.insert('', END, values=display_row)
                
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def get_data(self, ev):
        r = self.usertable.focus()
        content = self.usertable.item(r)
        row = content["values"]
        if not row:
            return
        username = row[1]
        role = row[2]
        self.var_username.set(username)
        self.var_role.set(role)
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            cur.execute("SELECT password FROM users WHERE username=?", (username,))
            pwd_row = cur.fetchone()
            if pwd_row and pwd_row[0] is not None:
                self.var_password.set(pwd_row[0])
        except Exception:
            pass
        finally:
            try:
                con.close()
            except Exception:
                pass

    def show(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM users")
            rows = cur.fetchall()
            self.usertable.delete(*self.usertable.get_children())
            for row in rows:
                display_row = (row[0], row[1], row[3], row[4])
                self.usertable.insert('', END, values=display_row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def clear(self):
        self.var_username.set("")
        self.var_password.set("")
        self.var_role.set("teacher")
        self.var_search.set("")

if __name__ == "__main__":
    root = Tk()
    obj = UserManagementClass(root)
    root.mainloop()
