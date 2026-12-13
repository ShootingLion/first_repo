import customtkinter as ctk


class frame_week(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master)
        self.grid_columnconfigure([0,1,2,3,4,5,6],weight=1)
    
    
    def create_week(self):
        btn_list=[]
        days_of_week=["Monday","Tuesday","Wednesday","Thusday","Friday","Saturday","Sunday"]
        for i in range(7):
            btn_placeholder=ctk.CTkButton(self,text=days_of_week[i],height=40)
            btn_placeholder.grid(row=0,column=i,padx=5,pady=5,sticky="nesw")
            btn_list.append(btn_placeholder)

class sub_window(ctk.CTkToplevel):
    def __init__(self,master):
        super().__init__(master)
        self.title("add an event")
        self.geometry("400x300")
        self.columnconfigure([0,1],weight=1)

    def add(self):
        self.label=ctk.CTkLabel(self,text="to add another event, put in the time and name")
        self.label.grid(row=0,column=0,columnspan=2,sticky="nesw")

        self.time=ctk.CTkEntry(self,placeholder_text="time (HH:MM)")
        self.time.grid(row=1,column=0,padx=5,sticky="nesw")

        self.name=ctk.CTkEntry(self,placeholder_text="name")
        self.name.grid(row=1,column=1,padx=5,sticky="nesw")
        self.after(100, self.lift)

        self.button=ctk.CTkButton(self,text="enter",command=self.destroy)
        self.button.grid(row=2,column=0,columnspan=2,sticky="nesw")
        
        self.bind("<Return>",lambda event:self.destroy())


    def get_sub(self):
        return [self.time,self.name]
    
class frame_normal(ctk.CTkFrame):
    def __init__(self,master,column_number):
        super().__init__(master)
        self.grid_columnconfigure(column_number,weight=1)
        self.sub=None
    
    
    
    def add_btn(self):
        
        self.btn1=ctk.CTkButton(self,text="add event",height=50,command=self.button_press)
        self.btn1.grid(row=0,column=0,padx=10,pady=10,sticky="nesw")
        self.btn2=ctk.CTkButton(self,text="add another event",height=50)
        self.btn2.grid(row=1,column=0,padx=10,pady=10,sticky="nesw")
    def button_press(self):

        if self.sub is None or not self.sub.winfo_exists():
            self.sub = sub_window(self)   # actually create the window
            self.sub.add()
        else:
            self.sub.focus()


    
    
    def add_frame_week(self):
        week_frame=frame_week(self)
        week_frame.create_week()
        week_frame.grid(row=0,column=0,sticky="nesw")
        return 0

class Main(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("My App")
        self.geometry("800x600")
        ctk.set_appearance_mode("dark")
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(0,weight=1)   
    


    def frame(self,row,column,add_btn=False):
        if add_btn==False:
            name=frame_normal(self,0)
            name.grid(row=row,column=column,padx=5,pady=5,sticky="nesw")
        elif add_btn==True:
            name=frame_normal(self,0)
            name.add_btn()
            name.grid(row=row,column=column,padx=5,pady=5,sticky="nesw")
        return name
    




main=Main()

side_bar=main.frame(row=0,column=0,add_btn=True)


big_one=main.frame(row=0,column=1)
big_one.add_frame_week()





main.mainloop()