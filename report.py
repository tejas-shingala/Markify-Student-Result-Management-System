from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk, messagebox
import sqlite3
class reportclass:
    def __init__(self, root, role="admin"):
        self.root = root
        self.role = str(role).lower() if role else "admin"
        self.root.title("student result management system")
        self.root.geometry("1200x480+80+170")
        self.root.config(background="white")
        self.root.focus_force()


        title = Label(self.root, text="view student results",padx=10,compound=LEFT, font=("goudy old style", 20, "bold"), bg="orange", fg="#262626").place(x=10,y=15,width=1180,height=50)

        self.var_search=StringVar()
        lbl_search=Label(self.root,text="search by roll no",font=("goudy old style",20,"bold"),bg="white").place(x=280,y=100)
        txt_search=Entry(self.root,textvariable=self.var_search,font=("goudy old style",20),bg="lightyellow").place(x=510,y=100,width=150)
        btn_search = Button(self.root, text="search", font=("goudy old style", 15,'bold'), bg='#03a9f4', fg='white', cursor="hand2", command=self.search).place(x=680,y=100, width=100, height=35)
        btn_clear = Button(self.root, text="clear", font=("goudy old style", 15,'bold'), bg='grey', fg='white', cursor="hand2", command=self.clear).place(x=800,y=100, width=100, height=35)

        lbl_roll=Label(self.root,text="roll no",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=150,y=230,width=150,height=50)
        lbl_name=Label(self.root,text="name",font=("goudy old style",15,"bold"),bg="white",bd="2",relief=GROOVE).place(x=300,y=230,width=150,height=50)
        lbl_course=Label(self.root,text="course",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=450,y=230,width=150,height=50)
        lbl_marks=Label(self.root,text="marks obtained",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=600,y=230,width=150,height=50)
        lbl_full=Label(self.root,text="total marks",font=("goudy old style",15,"bold"),bg="white",bd="2",relief=GROOVE).place(x=750,y=230,width=150,height=50)
        lbl_per=Label(self.root,text="percentage",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=900,y=230,width=150,height=50)

        self.roll=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.roll.place(x=150,y=280,width=150,height=50)
        self.name=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd="2",relief=GROOVE)
        self.name.place(x=300,y=280,width=150,height=50)
        self.course=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.course.place(x=450,y=280,width=150,height=50)
        self.marks=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.marks.place(x=600,y=280,width=150,height=50)
        self.full=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd="2",relief=GROOVE)
        self.full.place(x=750,y=280,width=150,height=50)
        self.per=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd="2",relief=GROOVE)
        self.per.place(x=900,y=280,width=150,height=50)

        if self.role != "student":
            btn_delete = Button(self.root, text="delete", font=("goudy old style", 15,'bold'), bg='red', fg='white', cursor="hand2", command=self.delete_result)
            btn_delete.place(x=520,y=350, width=150, height=35)

    def search(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_search.get() == "":
                messagebox.showerror("Error", "Please enter roll number to search", parent=self.root)
                return
                
            cur.execute("select * from result where roll=?",(self.var_search.get(),))
            row=cur.fetchone()
            if row!=None:
                self.roll.config(text="")
                self.name.config(text="")
                self.course.config(text="")
                self.marks.config(text="")
                self.full.config(text="")
                self.per.config(text="")
                
                
                self.roll.config(text=row[1]) 
                self.name.config(text=row[2])  
                self.course.config(text=row[3])  
                self.marks.config(text=row[4])  
                self.full.config(text=row[5])  
                try:
                    marks_val = float(row[4])
                    full_val = float(row[5])
                    if full_val > 0:
                        per_value = (marks_val * 100.0) / full_val
                        per_value = max(0.0, min(100.0, per_value))
                        per_text = f"{per_value:.2f}%"
                    else:
                        per_text = "0.00%"
                except Exception:
                    try:
                        per_text = f"{float(row[6]):.2f}%"
                    except Exception:
                        per_text = f"{row[6]}%"
                self.per.config(text=per_text)  
            else:
                messagebox.showerror("Error", "Record Not Found", parent=self.root)
                self.clear_display()
            
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    def clear_display(self):
        """Clear the display labels"""
        self.roll.config(text="")
        self.name.config(text="")
        self.course.config(text="")
        self.marks.config(text="")
        self.full.config(text="")
        self.per.config(text="")

    def clear(self):
        """Clear search field and display"""
        self.var_search.set("")
        self.clear_display()

    def delete_result(self):
        """Delete the currently displayed result"""
        if self.var_search.get() == "":
            messagebox.showerror("Error", "Please search for a result first", parent=self.root)
            return
            
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            
            cur.execute("select * from result where roll=?", (self.var_search.get(),))
            row = cur.fetchone()
            if row == None:
                messagebox.showerror("Error", "No result found to delete", parent=self.root)
                return
                
            
            op = messagebox.askyesno("Confirm", "Are you sure you want to delete this result?", parent=self.root)
            if op == True:
                cur.execute("delete from result where roll=?", (self.var_search.get(),))
                con.commit()
                messagebox.showinfo("Success", "Result deleted successfully", parent=self.root)
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

if __name__ == "__main__":
    root = Tk()
    obj=reportclass(root)
    root.mainloop()