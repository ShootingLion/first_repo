
class time_cell():
    def __init__(self, time, event):
        time.split(":")
        minute_time=int(time[0]+time[1])*60+int(time[3]+time[4])

        self.time = minute_time
        self.event = event


class time_structure():
    def __init__ (self,cells):
        self.cells = cells

    def get_cells(self,time=None):
        temp={}

        if time==None:
            for i in range(len(self.cells)):
                temp[self.cells[i].time]=self.cells[i].event
        else:
            time.split(":")
            time=int(time[0]+time[1])*60+int(time[3]+time[4])
            for i in range(len(self.cells)):
                if self.cells[i].time == time:
                    temp[time] = self.cells[i].event
        return temp


    def add (self,time_cell):
        self.cells.append(time_cell)
    
    def order(self):
        for i in range(len(self.cells)):
            for j in range(i+1,len(self.cells)):
                if self.cells[i].time > self.cells[j].time:
                    temporary=self.cells[i]
                    self.cells[i]=self.cells[j]
                    self.cells[j]=temporary
            

x,y,z=time_cell("01:30","a"),time_cell("02:00","b"),time_cell("03:00","c")
example=time_structure([y,x,z])
example.order()
print(example.get_cells())
print(example.get_cells("02:00"))

