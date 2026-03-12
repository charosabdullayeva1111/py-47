#7.03.2025
#mavzu:   masalalar yechish
#1-masala
class Box:
    push = True
    isfull = False
    def __init__(self,quti_hajmi):
        self.qutiHajm = quti_hajmi
        self.bush_quti = quti_hajmi
        
    def Thing(self, nom, hajm):
        self.nomi = nom
        self.hajmi = hajm
        self.qutiHajm  -= self.hajmi
        if self.qutiHajm <= self.bush_quti:
            print("🎶solish mumkin👻:  ", True)
        else: 
            self.push = False
        if self.push:
            print("🐼bosh joy👻:  ", quti.hajmi)
        else:
            self.isfull = True
            print("🕊️quti to'lgan👻!")
    
quti = Box(int(input("🪼quti hajmi👻:  ")))
quti.Thing(input("🪼maxsulotlar nomi👻:  "),int(input("🕊️hajmi👻: ")))

#1-masala 2
class buyumlar:
    def __init__(self,nomi, hajmi):
        self.nomi = nomi
        self.hajmi = hajmi
        
        
class box :
    def __init__(self,quti_hajmi):
        self.qutiHajm = quti_hajmi
        self.bush_quti = quti_hajmi
        
    def Thing(self, nom, hajm):
        self.nomi = nom
        self.hajmi = hajm
        self.qutiHajm  -= self.hajmi
        if self.qutiHajm <= self.bush_quti:
            print("🎶solish mumkin👻:  ", True)
        else: 
            self.push = False
        if self.push:
            print("🐼bosh joy👻:  ", quti.hajmi)
        else:
            self.isfull = True
            print("🕊️quti to'lgan👻!")
    
quti = Box(int(input("🪼quti hajmi👻:  ")))
quti.Thing(input("🪼maxsulotlar nomi👻:  "),int(input("🕊️hajmi👻: ")))


