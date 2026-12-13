
class time_cell():
    def __init__(self, time, event):
        time.split(":")
        minute_time=int(time[0]+time[1])*60+int(time[3]+time[4])

        self.time = minute_time
        self.event = event



class day_structure():
    def __init__(self,day,cells):
        self.day=day
        self.cells=cells
        self.day_dict={}
        for i in range(len(self.cells)):
            self.day_dict[self.cells[i].time]=self.cells[i].event

    def conver(self,time):
        time.split(":")
        minute_time=int(time[0]+time[1])*60+int(time[3]+time[4])
        return minute_time

    def get_cells(self,time=None):
        if time==None:
            for i in range(len(self.cells)):
                self.day_dict[self.cells[i].time]=self.cells[i].event
            return self.day_dict
        else:
            time = self.conver(time)
            for i in range(len(self.cells)):
                if self.cells[i].time == time:
                    return self.cells[i]


        
class week_structure():
    def __init__(self,week,days):
        self.week=week
        self.days=days #this is a list of day classes
        #days has a maximum of 7 elements
        self.list=[]
        for i in range(len(self.days)):
            self.list.append(self.days[i].day_dict) #list of days in a list of dictionary format

    def get_week(self,day=None):
        if day==None:
            return self.list
        else:
            for i in range(len(self.list)):
                if self.days[i].day == day:
                    return self.list[i]



class time_structure():
    def __init__ (self,weeks):
        self.weeks = weeks #week are a a list of all the week objects
        self.dicti={} #this is a dictionary of all the weeks
        for i in range(len(self.weeks)):
            self.dicti[self.weeks[i].week] = self.weeks[i]
    
    def get_week(self,weeknumb=None):
        temp=[]
        if weeknumb==None:
            for i in range(len(self.dicti)):
                temp.append(self.dicti[self.weeks[i].week].get_week())
            return temp

        else:
            return self.dicti[weeknumb].get_week()

    
    def add (self,week):
        self.weeks.append(week)
        self.dicti[week.week]=week

    def remove(self,week):
        for i in range(len(self.weeks)):
            if self.weeks[i].week==week:
                del self.weeks[i]
                del self.dicti[week]
                break



   
    



list_of_varibles=["a","b","c","d","e","f","g","h","i","j","k","l"]
list_of_times=["00:05","01:00","03:00","03:45","04:02","05:00","06:00","07:50","08:00","09:00","10:00","11:00","12:00"]

for i in range(len(list_of_varibles)):
    list_of_varibles[i]=time_cell(list_of_times[i],list_of_varibles[i])

day_expl1=day_structure("Monday",list_of_varibles[0:3])
day_expl2=day_structure("Tuesday",list_of_varibles[3:6])

day_expl3=day_structure("Wednesday",list_of_varibles[6:9])
day_expl4=day_structure("Thursday",list_of_varibles[9:12])

week1=week_structure(1,[day_expl1,day_expl2])
week2=week_structure(2,[day_expl3,day_expl4])

time_stru=time_structure([week1,week2])
print(time_stru.get_week())

print(time_stru.weeks[0].days[1].get_cells("03:45").event)

