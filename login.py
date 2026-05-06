from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
from tkinter import ttk
import sqlite3
from dashboard import rms
from report import reportclass

class LoginClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System - Login")
        self.root.geometry("400x560+500+150")
        self.root.config(background="white")
        self.root.focus_force()
        self.root.resizable(False, False)

        
        try:
            logo_img = Image.open("images/logo.jpeg")
            logo_img = logo_img.resize((80, 80), Image.LANCZOS)
            self.logo = ImageTk.PhotoImage(logo_img)
        except:
            self.logo = None


        title = Label(self.root, text="Student Result Management System", 
                     font=("goudy old style", 20, "bold"), bg="#033054", fg="white")
        title.pack(fill=X)

        
        if self.logo:
            logo_label = Label(self.root, image=self.logo, bg="white")
            logo_label.place(x=160, y=80)
        
        subtitle = Label(self.root, text="Login", font=("goudy old style", 15, "bold"), 
                        bg="white", fg="#262626")
        subtitle.place(x=180, y=180)

        
        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        login_frame.place(x=50, y=220, width=300, height=260)

        self.var_role = StringVar(value="student")
        lbl_role = Label(login_frame, text="Role:", font=("goudy old style", 15, "bold"), 
                        bg="white", fg="#262626")
        lbl_role.place(x=20, y=10)
        self.cmb_role = ttk.Combobox(login_frame, textvariable=self.var_role, state="readonly",
                                     values=("teacher", "student"), font=("goudy old style", 12))
        self.cmb_role.place(x=20, y=40, width=260, height=28)

        lbl_user = Label(login_frame, text="Username:", font=("goudy old style", 15, "bold"), 
                        bg="white", fg="#262626")
        lbl_user.place(x=20, y=80)
        
        self.txt_username = Entry(login_frame, text="", font=("goudy old style", 15, "bold"), 
                                 bg="#f0f0f0", fg="#262626")
        self.txt_username.place(x=20, y=110, width=260, height=30)

        
        lbl_pass = Label(login_frame, text="Password:", font=("goudy old style", 15, "bold"), 
                        bg="white", fg="#262626")
        lbl_pass.place(x=20, y=150)
        
        self.txt_password = Entry(login_frame, text="", font=("goudy old style", 15, "bold"), 
                                 bg="#f0f0f0", fg="#262626", show="*")
        self.txt_password.place(x=20, y=180, width=220, height=30)
        self._password_visible = False
        self.btn_pw_eye = Button(login_frame, text="👁", font=("goudy old style", 12, "bold"),
                                 bg="white", fg="#262626", bd=0, cursor="hand2",
                                 command=self.toggle_password_visibility, relief=FLAT, activebackground="white")
        self.btn_pw_eye.place(x=245, y=180, width=35, height=30)

        
        btn_login = Button(login_frame, text="Login", font=("goudy old style", 15, "bold"), 
                          bg="#2196f3", fg="white", cursor="hand2", command=self.login)
        btn_login.place(x=100, y=220, width=120, height=35)

        
        footer = Label(self.root, text="SRMS - Login System\nDefault: admin/admin123", 
                      font=("goudy old style", 10), bg="#262626", fg="white")
        footer.place(x=0, y=530, width=400, height=30)

        
        self.root.bind('<Return>', lambda e: self.login())
        
        
        self.txt_username.focus()

    def toggle_password_visibility(self):
        try:
            self._password_visible = not getattr(self, "_password_visible", False)
            if self._password_visible:
                self.txt_password.config(show="")
                self.btn_pw_eye.config(text="🙈")
            else:
                self.txt_password.config(show="*")
                self.btn_pw_eye.config(text="👁")
        except Exception:
            pass

    def login(self):
        username = self.txt_username.get().strip()
        password = self.txt_password.get().strip()
        
        if username == "" or password == "":
            messagebox.showerror("Error", "Username and Password are required!", parent=self.root)
            return
        
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
            user = cur.fetchone()
            
            if user:
                selected = self.var_role.get().lower() if hasattr(self, 'var_role') else "teacher"
                role = "student" if selected == "student" else "admin"

                messagebox.showinfo("Success", f"Welcome {username}!", parent=self.root)
                self.root.withdraw()
                if role == "student":
                    self.open_report_only()
                else:
                    self.open_dashboard(role)
            else:
                messagebox.showerror("Error", "Invalid Username or Password!", parent=self.root)
                self.txt_password.focus()
            con.close()
                
        except Exception as ex:
            messagebox.showerror("Error", f"Database Error: {str(ex)}", parent=self.root)

    def open_dashboard(self, role="admin"):
        """Open the main dashboard with role-based UI (same Tk app)."""
        try:
            dashboard_root = Toplevel(self.root)
            dashboard_obj = rms(dashboard_root, user_role=role)
            
            
            def on_dashboard_close():
                try:
                    dashboard_root.destroy()
                finally:
                    self.root.deiconify()
                    self.txt_username.delete(0, END)
                    self.txt_password.delete(0, END)
                    self.txt_username.focus()
            
            dashboard_root.protocol("WM_DELETE_WINDOW", on_dashboard_close)
            
        except Exception as ex:
            messagebox.showerror("Error", f"Error opening dashboard: {str(ex)}", parent=self.root)
            self.root.deiconify()  

    def open_report_only(self):
        """Open only the report view for students (no dashboard)."""
        try:
            report_win = Toplevel(self.root)
            report_win.title("View Result")
            reportclass(report_win, role="student")

            def on_close():
                try:
                     report_win.destroy()
                finally:
                    self.root.deiconify()
                    self.txt_username.delete(0, END)
                    self.txt_password.delete(0, END)
                    self.txt_username.focus()
            report_win.protocol("WM_DELETE_WINDOW", on_close)
        except Exception as ex:
            messagebox.showerror("Error", f"Error opening report: {str(ex)}", parent=self.root)
            self.root.deiconify()

if __name__ == "__main__":
    root = Tk()
    obj = LoginClass(root)
    root.mainloop()
