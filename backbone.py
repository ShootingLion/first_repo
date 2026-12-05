
class time_cell():
    def __init__(self, time, event):
        time.split(":")
        minute_time=int(time[0]+time[1])*60+int(time[3]+time[4])

        self.time = minute_time
        self.event = event



class time_structure():
    def __init__ (self,cells):
        self.cells = cells #cells are a a list of all the time_cell objects
        self.dicti={} #this is a dictionary of all the time cells, with time as the index
        
        #self.dicti will be the main dictionary
        for i in range(len(self.cells)):
            self.dicti[self.cells[i].time]=self.cells[i].event  #self.cells[i].time is the index, self.cells[i].event is the value

    
    def conver_time(self,time):  #turn time in hh:mm format into minutes
        time.split(":")
        time=int(time[0]+time[1])*60+int(time[3]+time[4])
        return time
    
    def get_cells(self,time=None):
        
        if time==None:
            return self.dicti
        
        else:
            time = self.conver_time(time)
            for i in range(len(self.cells)):
                if self.cells[i].time == time:
                    return {self.cells[i].time:self.cells[i].event}

    def add (self,time_cell):
        self.cells.append(time_cell)
        self.dicti[time_cell.time] = time_cell.event

    def remove(self,time):
        time = self.conver_time(time)
        temp=self.dicti[time]
        self.dicti.pop(time) #remove from dictionary
        for i in range(len(self.cells)): #remove from list
            if self.cells[i].time == time:
                self.cells.remove(self.cells[i])
                break


    def add (self,time_cell):
        self.cells.append(time_cell)
    
    def order(self):
        for i in range(len(self.cells)):
            for j in range(i+1,len(self.cells)): #i+1 to avoid comparing the same cell with itself
                if self.cells[i].time > self.cells[j].time:
                    temporary=self.cells[i]
                    self.cells[i]=self.cells[j]
                    self.cells[j]=temporary



x,y,z=time_cell("01:30","a"),time_cell("02:00","b"),time_cell("03:00","c")
example=time_structure([y,x,z])
example.order()
print(example.get_cells(),"               (this is for the get function, with no input)")
print(example.get_cells("02:00") ,"                                 (this is for the get function, with input)")
example.remove("01:30")
print(example.get_cells() ,"                   (this is get after i removed an element)")
