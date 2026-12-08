class FBSStudent:
    stCount=0
    def __init__(self,frn,name,batch):
        self.FRN=frn
        self.name=name
        self.batch=batch

    def getId(self):
        return self.frn
    def setId(self, newfrn):
        self.id = newfrn
    
    def getName(self):
        return self.name
    def setName(self, newName):
        self.name = newName
    
    def getSal(self):
        return self.batch
    def setSal(self, newbatch):
        self.sal = newbatch

    def disply(self):
        print(f"FRN={self.FRN}\tName={self.Name}\tBatch={self.batch}")
#FBS Student Ends Here....................................................
class Plstudent(FBSStudent):
    def __init__(self,frn,name,batch,cName):
        super().__init__(frn,name,batch)
        self.cName=cName
    def getcName(self):
        return self.cName
    def setcName(self, newcName):
        self.cName = newcName

    def disply(self):
        super().disply()
        print(f"CName={self.cName}")
s1=FBSStudent(1,"Rahul","June26")
s2=FBSStudent(7,"MSD","June26")