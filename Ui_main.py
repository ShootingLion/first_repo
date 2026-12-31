import customtkinter as ctk

class Day():
    def __init__(self,activites):#list with time at index 0, event at index 1
        self.activites=[]
        self.activites.append(activites)
        
    def get(self):
        return [self.activities]


class frame_week(ctk.CTkFrame):
    def __init__(self,master,days):#day in a dictionary of day classes, with button as index, primeraly, None
        super().__init__(master)
        self.grid_columnconfigure([0,1,2,3,4,5,6],weight=1)
        self.days=days
        self.dicti_days={}
    


    
    def create_week(self,week): #happens when it is made with frame_normal
        self.btn_list=[]
        days_of_week=["Monday","Tuesday","Wednesday","Thusday","Friday","Saturday","Sunday"]
        self.text=ctk.CTkLabel(self,text="week "+str(week),width=100)
        self.text.grid(row=0,column=0)
        for i in range(7):
            btn_placeholder=ctk.CTkButton(self,text=days_of_week[i],height=150,width=200,
                                          fg_color="SlateBlue3",hover_color="SlateBlue3")
            btn_placeholder.grid(row=0,column=i+1,padx=5,pady=5,sticky="nesw")
            self.btn_list.append(btn_placeholder)
            

    def make_days_real(self):
        for i in range(7):
            self.days[self.btn_list[i]]=Day((00,None))

    def change_day(self,button,data):
        self.days[button]=Day((data[0],data[1]))




    def get_dictionary (self):
        print( self.dicti_days)
    
    def get_btn_list(self):
        return self.btn_list

    def get_days(self):
        return self.days

class sub_window(ctk.CTkToplevel):
    def __init__(self,master,week_number):
        super().__init__(master)
        self.title("add an event")
        self.geometry("400x300")
        self.columnconfigure([0,1,3],weight=1)
        self.week_number=week_number

    def add(self):
        self.label=ctk.CTkLabel(self,text="to add another event, put in the day ,time and name")
        self.label.grid(row=0,column=0,columnspan=3,sticky="nesw")

        self.week=ctk.CTkEntry(self,placeholder_text="week number")
        self.week.grid(row=1,column=0,padx=5,sticky="nesw")

        self.time=ctk.CTkEntry(self,placeholder_text="time (HH:MM)")
        self.time.grid(row=1,column=1,padx=5,sticky="nesw")

        self.name=ctk.CTkEntry(self,placeholder_text="name")
        self.name.grid(row=1,column=2,padx=5,sticky="nesw")

        self.day=ctk.CTkComboBox(self,values=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
        self.day.grid(row=2,column=1,padx=5,pady=5,sticky="nesw")

        self.down=ctk.CTkComboBox(self,values=["select color","blue","magenta","red","yellow","orange","green","lime"])
        self.down.grid(row=2,column=0,padx=5,pady=5,sticky="nesw")
        self.after(100, self.lift)

        self.button=ctk.CTkButton(self,text="enter",command=self.change)
        self.button.grid(row=3,column=0,columnspan=3,padx=10,pady=10,sticky="nesw")


        self.bind("<Return>",lambda a:self.change())
        

    def get_sub(self):
        return [self.day,self.time,self.name,self.down]

    def present(self):
        
        self.exit= [self.day.get(),self.time.get(),self.name.get()]
        self.destroy()
        print(self.exit)

    def change(self):
        if self.checks_for_change()==True:

            week=int(self.week.get())
            

            name=self.name.get()
            color=self.down.get()
            day=0

            days_of_the_week=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
            #change day into number
            for i in range(6):
                if days_of_the_week[i]==self.day.get():
                    day=i
                    print([week,day,name,color])
            
            self.master.change_frame_week(week_numb=week,day=day,new_name=name,new_color=color,time=self.time)
            self.destroy()

    def checks_for_change(self):
        #checks
        sp_week=self.week.get()

        sp_time=self.time.get()
        go_name=self.name.get()
        first_check=False

        #presence check
        if (sp_week!="")and (sp_time!="")and (go_name!=""):
            
            #print("pass first")
            first_check=True

        spli_time=sp_time.split(":")
        colon_check=False

        #check for colons
        if (first_check==True) and (spli_time[0]!=sp_time and spli_time[1]!=None ):
            #print("pass second")
            colon_check=True


        length_check=False
        #check for correct length
        if (colon_check==True) and len(sp_week)==1 and (len(spli_time[1])==2 and len(spli_time[0])==2):
            
            #print("pass third")

            length_check=True

        type_check=False
        #type check
        if length_check==True:
            try:
                int (sp_week)
                int (spli_time[0])
                int (spli_time[1])
                str (go_name)
            except ValueError:
                print("ValueError")
            else:
                type_check=True
                #print("check 4")

        interval_check=False
        #interval check
        if (type_check==True) and (0<=int(sp_week)<=self.week_number) and (0<=int(spli_time[0])<=24 and 0<=int(spli_time[1])<=60):
            interval_check=True
            #print("5")
            return True
        else:
            return False

class frame_normal(ctk.CTkFrame):
    def __init__(self,master,number_of_weeks):
        super().__init__(master)
        #self.grid_columnconfigure(column_number,weight=1)
        self.sub=None
        self.week_number=number_of_weeks
        #self.week_list=[]
        self.week=None

 
    
    
    
    def add_btn(self):#for side frame
        
        self.btn1=ctk.CTkButton(self,text="add event",height=75,width=10,
                                hover_color="SlateBlue2",fg_color="SlateBlue3",command=self.button_press)
        self.btn1.grid(row=0,column=0,padx=10,pady=10,sticky="nesw")
        self.btn2=ctk.CTkButton(self,text="add another event",height=75,width=50,
                                hover_color="SlateBlue2",fg_color="SlateBlue3",command=self.button_press)
        self.btn2.grid(row=1,column=0,padx=10,pady=10,sticky="nesw")

    def button_press(self):

        if self.sub==None or not self.sub.winfo_exists():
            self.sub = sub_window(self,self.week_number)   # actually create the mini window
            self.sub.add()
        else:
            self.sub.focus()


    


    def add_frames_weeks(self,days):#days in dictionary of days,
        #                                   to pass on to frame_week

       
        global week_list
        week_list=[]
        for i in range(self.week_number):
            week_frame=frame_week(self,days)
            week_frame.create_week(i)
            week_frame.make_days_real()
            week_frame.grid(row=i,column=0,sticky="nesw")
            week_list.append(week_frame)

        return week_list



    #def change_memory(self,week_numb,day,new_name,time):
    #    if self.week!=None:



    def change_frame_week(self,week_numb,day,new_name,new_color,time):
        
        if self.week!=None:
            
            print("in there")
            
            target_week=self.week[week_numb]
            buttons=target_week.get_btn_list()
            target_button=buttons[day]

            target_button.configure(text=new_name)

            #print(target_week,target_button)

            target_button.configure(fg_color=new_color,hover_color=new_color)
            
            #change the day into numbers
            days_of_the_week=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
            for i in range(len(days_of_the_week)):
                if days_of_the_week[i]==day:
                    day=days_of_the_week[i]

            #print(week_list)
            week_frame=week_list[day]
            week_frame.change_day(target_button,(time,new_name))

            print("exit")
        else:
            print(self.week)

    def get_frame(self):
        return self.week_list
    
    
        

class Main(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("My App")
        self.geometry("800x600")
        
        ctk.set_appearance_mode("dark")
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(0,weight=1)  
        self.test=1 
        

    def add_frame(self,row,column,add_btn=False):
        #add btn is for the side frame
        if add_btn==False:
            name=frame_normal(self,4)
            name.grid(row=row,column=column,padx=5,pady=5,sticky="nesw")
        elif add_btn==True:
            name=frame_normal(self,4)
            name.add_btn()
            name.grid(row=row,column=column,padx=5,pady=5,sticky="ns")
        return name #output the frame_normal class


    def connect(self,frame1,frame2):
        frame1.week=frame2



    


    
x=Main()

side_frame=x.add_frame(row=0,column=0,add_btn=True)

normal_frame=x.add_frame(row=0,column=1) #frame normal


week_frame=normal_frame.add_frames_weeks(days={})# adding the chalendar(weeks recursevly) to the frame
normal_frame.week=week_frame
x.connect(normal_frame,week_frame)


#link the two frames VERY IMPORTANT 
x.connect(frame1=side_frame,frame2=week_frame)
side_frame.week=week_frame




normal_frame.change_frame_week(week_numb=1, day=3, new_name="groow", new_color="green",time=15)
#print(normal_frame.week)

x.mainloop()
