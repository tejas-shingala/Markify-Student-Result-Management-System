from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk, messagebox
import sqlite3
import sys
from course import courseclass
from student import studentclass
from result import resultclass
from report import reportclass

class rms:
    def __init__(self, root, user_role="admin"):
        self.root = root
        self.user_role = user_role
        self.root.title("result management system")
        self.root.geometry("1528x784+0+0")
        self.root.configure(background="white")
 
        logo_img = Image.open("images/logo.jpeg")  
        logo_img = logo_img.resize((50, 50), Image.LANCZOS)
        self.logo_dash = ImageTk.PhotoImage(logo_img)

        
        self.title = Label(self.root, text="Result Management System", padx=10, compound=LEFT,
                      image=self.logo_dash, font=("goudy old style", 20, "bold"),
                      bg="#2f3a44", fg="#f4f4f4")
        self.title.place(x=0, y=0, relwidth=1, height=50)

    
        self.root.iconphoto(False, self.logo_dash)
        
        base_bg = "#2f3a44"      # charcoal
        hover_bg = "#3b4752"     # lighter on hover
        active_bg = "#26303a"    # darker when pressed
        text_fg = "#f4f4f4"

        self.btn_course = Button(self.root, text="Course", font=("goudy old style",15,"bold"),
                                 bg=base_bg, fg=text_fg, cursor="hand2", bd=0, highlightthickness=0,
                                 activebackground=active_bg, activeforeground=text_fg, command=self.add_course)
        self.btn_course.place(x=30,y=75,width=200,height=40)
        self._apply_hover(self.btn_course, base_bg, hover_bg)

        self.btn_student = Button(self.root, text="Student", font=("goudy old style",15,"bold"),
                                  bg=base_bg, fg=text_fg, cursor="hand2", bd=0, highlightthickness=0,
                                  activebackground=active_bg, activeforeground=text_fg, command=self.add_student)
        self.btn_student.place(x=280,y=75,width=200,height=40)
        self._apply_hover(self.btn_student, base_bg, hover_bg)

        self.btn_result = Button(self.root, text="Result", font=("goudy old style",15,"bold"),
                                 bg=base_bg, fg=text_fg, cursor="hand2", bd=0, highlightthickness=0,
                                 activebackground=active_bg, activeforeground=text_fg, command=self.add_result)
        self.btn_result.place(x=530,y=75,width=200,height=40)
        self._apply_hover(self.btn_result, base_bg, hover_bg)

        self.btn_view = Button(self.root, text="View Student Result", font=("goudy old style",15,"bold"),
                               bg=base_bg, fg=text_fg, cursor="hand2", bd=0, highlightthickness=0,
                               activebackground=active_bg, activeforeground=text_fg, command=self.add_report)
        self.btn_view.place(x=780,y=75,width=200,height=40)
        self._apply_hover(self.btn_view, base_bg, hover_bg)

        self.btn_user_mgmt = Button(self.root, text="User Management", font=("goudy old style",15,"bold"),
                                    bg=base_bg, fg=text_fg, cursor="hand2", bd=0, highlightthickness=0,
                                    activebackground=active_bg, activeforeground=text_fg, command=self.add_user_management)
        self.btn_user_mgmt.place(x=1030,y=75,width=200,height=40)
        self._apply_hover(self.btn_user_mgmt, base_bg, hover_bg)

        self.btn_logout = Button(self.root, text="Logout", font=("goudy old style",15,"bold"),
                                 bg=base_bg, fg=text_fg, cursor="hand2", bd=0, highlightthickness=0,
                                 activebackground=active_bg, activeforeground=text_fg, command=self.logout)
        self.btn_logout.place(x=1280,y=75,width=200,height=40)
        self._apply_hover(self.btn_logout, base_bg, hover_bg)

        self.root.bind_all("<Return>", self._focus_next_on_enter)

        self.bg_image_path = "images/graduation.jpg"
        self.bg_label = Label(self.root, bg="white")
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        self._update_background()
        self.root.bind("<Configure>", lambda e: self._update_background())
        self.bg_label.lower()

        self.lbl_course = Label(self.root,text="total courses\n[ 0] ",font=("goudy old style", 20),bd=10,relief=RIDGE,bg="#e43b06",fg="white")
        self.lbl_course.place(x=600,y=530,width=300,height=100)

        self.lbl_student = Label(self.root,text="total students\n[ 0] ",font=("goudy old style", 20),bd=10,relief=RIDGE,bg="#0676ad",fg="white")
        self.lbl_student.place(x=910,y=530,width=300,height=100)

        self.lbl_result = Label(self.root,text="total result\n[ 0] ",font=("goudy old style", 20),bd=10,relief=RIDGE,bg="#038074",fg="white")
        self.lbl_result.place(x=1220,y=530,width=300,height=100)

        btn_refresh = Button(self.root, text="Refresh Statistics", font=("goudy old style",15,"bold"),bg="#4caf50",fg="white", cursor="hand2",command=self.update_statistics)
        btn_refresh.place(x=910,y=650,width=200,height=40)

        footer = Label(self.root, text="SRMS-Result Management System\n contact us for any technical issue ",compound=LEFT, font=("goudy old style", 12), bg="#262626", fg="white")
        footer.pack(side=BOTTOM, fill=X)
        
        self.update_statistics()

        # If logged-in user is a student, show only the report view and hide dashboard
        if self.user_role == "student":
            self._launch_student_view_only()

    def get_course_count(self):
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM course")
            count = cur.fetchone()[0]
            con.close()
            return count
        except Exception as ex:
            print(f"Error getting course count: {ex}")
            return 0

    def get_student_count(self):
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM student")
            count = cur.fetchone()[0]
            con.close()
            return count
        except Exception as ex:
            print(f"Error getting student count: {ex}")
            return 0

    def get_result_count(self):
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM result")
            count = cur.fetchone()[0]
            con.close()
            return count
        except Exception as ex:
            print(f"Error getting result count: {ex}")
            return 0

    def update_statistics(self):
        try:
            course_count = self.get_course_count()
            student_count = self.get_student_count()
            result_count = self.get_result_count()
            
            self.lbl_course.config(text=f"total courses\n[{course_count}]")
            self.lbl_student.config(text=f"total students\n[{student_count}]")
            self.lbl_result.config(text=f"total result\n[{result_count}]")
            
        except Exception as ex:
            print(f"Error updating statistics: {ex}")

    def add_course(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=courseclass(self.new_win)
        self.root.after(1000, self.update_statistics)

    def add_student(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=studentclass(self.new_win)
        self.root.after(1000, self.update_statistics)

    def add_result(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=resultclass(self.new_win)
        # Update statistics after result operations
        self.root.after(1000, self.update_statistics)

    def add_report(self):
        self.new_win=Toplevel(self.root)
        # Admin/teacher view can delete
        role = "admin" if self.user_role != "student" else "student"
        self.new_obj=reportclass(self.new_win, role=role)

    def add_user_management(self):
        self.new_win=Toplevel(self.root)
        from user_management import UserManagementClass
        self.new_obj=UserManagementClass(self.new_win)

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.root.quit()

    def exit_application(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.root.quit()

    def _focus_next_on_enter(self, event):
        try:
            current_widget = self.root.focus_get()
            if current_widget is None:
                return "break"
            next_widget = current_widget.tk_focusNext()
            if next_widget is not None:
                next_widget.focus_set()
            return "break"
        except Exception:
            return "break"

    def _launch_student_view_only(self):
        try:
            self.root.withdraw()
            student_window = Toplevel(self.root)
            student_window.title("View Result")
            reportclass(student_window, role="student")
            def on_close():
                try:
                    student_window.destroy()
                    self.root.deiconify()
                except Exception:
                    pass
            student_window.protocol("WM_DELETE_WINDOW", on_close)
        except Exception as ex:
            messagebox.showerror("Error", f"Unable to open student view: {str(ex)}")

    def _update_background(self):
        try:
            try:
                img = Image.open(self.bg_image_path)
            except Exception:
                img = Image.open("images/background2.jpg")
            width = max(self.root.winfo_width(), 1)
            height = max(self.root.winfo_height(), 1)
            resized = img.resize((width, height), Image.LANCZOS)
            self._bg_photo = ImageTk.PhotoImage(resized)
            self.bg_label.config(image=self._bg_photo)
            self.bg_label.lower()
            self.title.lift()
        except Exception:
            pass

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

if __name__ == "__main__":
    root = Tk()
    # Optional CLI: python dashboard.py student | admin
    role = "admin"
    try:
        if len(sys.argv) > 1 and sys.argv[1].lower() in ("student", "admin"):
            role = sys.argv[1].lower()
    except Exception:
        role = "admin"
    obj = rms(root, user_role=role)
    root.mainloop()
