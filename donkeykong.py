import re,random
from actor import Actor, Arena

class Mario(Actor):
    def __init__(self,pos):
        self._x, self._y =pos
        self._w, self._h = 8,8
        self._speed, self._jump = 2, -6
        self._dx, self._dy = self._speed, 0
        self._climbing = False
        self._movingR,self._movingL = True,False #variabili per lo spostamento a destra e a sinistra di Mario
        self._animation=0 #variabile per la gestione del cambio dell'animazione
        self._jumping=False
    
    def move(self, arena):
        keys = arena.current_keys()
        platform = ladder = None
        for other in arena.collisions():
            #Controlliamo se Mario incontra una ladder, una piattaforma, se ha perso o se ha vinto
            if isinstance(other, Ladder):
                ladder = other
            elif isinstance(other, Platform):
                platform = other
            elif isinstance(other,Barrel):
                BounceGame.lose(arena)
            elif isinstance(other,CheckVictory):
                BounceGame.victory()

        #Sale o scende solo se è su una piattaforma e non sta saltando
        if platform and ladder and ("ArrowUp" in keys or "ArrowDown" in keys):
            x,y = ladder.pos()
            ladderX,ladderY = ladder.size()
            if x<=self._x+(self._w/2)<=x+ladderX:
                self._climbing= True

        if ladder:
            #Impediamo a Mario di salire sulle scale interrotte
            x,y = ladder.pos()
            if (x==80 and y==211) or (x==64 and y==144) or (x==88 and y ==82) or (x==168 and y==109):
                self._climbing=False

        #Controlliamo se vuole salire o scendere        
        if self._climbing:
            #Funzione per gestire il comportamento di Mario sulle scale
            self.ladder(ladder,keys)
        else:
            if platform:
                other_x, other_y = platform.pos()
                if self._dy >= 0:
                    self._y = other_y - self._h
                    self._dy = 0
                    #Funzione per gestire il salto di Mario
                    self.jump(platform,keys)
                else:
                    if self._y - self._dy < other_y + platform.size()[1]:
                        self._y = other_y + platform.size()[1]  # Impedisce la collisione con il soffitto
                        self._dy = 1

            #Funzione per gestire i movimenti di Mario
            self.movement(keys,arena)
                    
            self._y = self._y + self._dy
            if not platform:
                self._dy += 1  # gravità
            
    def ladder(self,ladder,keys):
        ladder = ladder
        if not ladder:
            self._climbing = False
        elif "ArrowUp" in keys and self._climbing:
            self._y -= self._speed
            if self._animation<5:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (167,23), (13, 16))
                self._animation+=1
            elif 5 <= self._animation < 10:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (126,23), (13, 16))
                self._animation+=1

            if self._animation==10:
                self._animation=0
        elif "ArrowDown" in keys and self._climbing:
            self._y += self._speed
            if self._animation<5:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (167,23), (13, 16))
                self._animation+=1
            elif 5 <= self._animation < 10:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (126,23), (13, 16))
                self._animation+=1

                if self._animation==10:
                    self._animation=0
        else:
            g2d.draw_image_clip("donkey-kong.png", m.pos(), (145,24), (16,15))
    
    def jump(self,platform,keys):
        if "Spacebar" in keys:
            self._dy = self._jump  # jump
            self._jumping = True
            if self._movingR and self._jumping:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (197, 3), (15, 16))
            elif self._movingL and self._jumping:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (94, 3), (15, 16))            
            if platform:
                self._jumping=False
    
    def movement(self,keys,arena):
        arena_w, arena_h = arena.size()
        moving = False
        #Mario va a destra
        if "ArrowRight" in keys and (self._x+self._dx <= arena_w-self._w):     
            self._x = (self._x + self._dx)
            if self._animation<5:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (176, 4), (15, 16))
                self._animation+=1
            elif 5 <= self._animation <10:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (198, 4), (15, 16))
                self._animation+=1
                    
            if self._animation==10:
                self._animation=0
                
            moving = True
            self._movingR = True
            self._movingL = False
                
        #Mario va a sinistra    
        elif "ArrowLeft" in keys and 0 <= self._x+self._dx:
            self._x = (self._x - self._dx)
            if self._animation<5:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (115, 4), (15, 15))
                self._animation+=1
            elif 5 <= self._animation <10:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (93, 4), (15, 15))
                self._animation+=1
                    
            if self._animation==10:
                self._animation=0
                
            moving = True
            self._movingR = False
            self._movingL = True
        
        #Sprite corretto in base all'ultimo movimento    
        if not moving:
            if self._movingR and not self._jumping:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (158,3), (11,16))
            if self._movingL and not self._jumping:
                g2d.draw_image_clip("donkey-kong.png", m.pos(), (136,3), (11,16))

    
    def pos(self):
        return self._x, self._y

    def size(self):
        return self._w, self._h

    def sprite(self):
        return 0,20

class Barrel(Actor):
    def __init__(self,pos):
        self._x, self._y = pos
        self._w, self._h = 7,7
        self._speed, self._jump = 2, -6
        self._climbingBarrel = False # variabile per far arrampicare il barile 
        self._climbingBarOnf = False  # variabile per far arrampicare il barile infupcato
        self._descendDirection,self._upwardDirection = True,True #variabili epr la gestione delle direzioni dei barili,normale e infuocato
        self._dx, self._dy = self._speed, 0
        self._onFire = False
        self._climb=0
        self._dimLadderX=0 #variabile per la memorizzazione della x della ladder corrente
        self._dimSelLadderX=0 #variabile per la memorizzazione della larghezza della ladder corrente
        self._animation, self._animationDown = 0, 0 #variabili per la gestione dell'animazione del barile

    def move(self,arena):
        platform = ladder = firebarrel = None
        
        for other in arena.collisions():
            #Controlliamo se il barile incontra una ladder, una piattaforma o il barile infuocato
            if isinstance(other, Platform):
                platform = other
            if isinstance(other, Ladder):
                ladder = other
            if isinstance(other, FireBarrel):
                firebarrel = other

        if platform:
                other_x, other_y = platform.pos()
                if self._dy >= 0 and not self._climbingBarrel:
                    self._y = other_y - self._h
                    self._dy = 0
       
        #Discesa barile
        if ladder and not self._onFire:
            x,y = ladder.pos()
            ladderX,ladderY = ladder.size()

            #controllo che il barile si arrampichi su una ladder diversa da quella precedente e nel caso decide randomicamente di scenderla
            if(self._dimLadderX!=x):
                self._dimLadderX=x
                self._dimSelLadderX=ladderX
                self._climb=random.choice([-1,1])
            #se il barile è su una ladder e la vuole scendere si arrampica
            if self._y+self._h < (y+ladderY-self._h) and (x<=self._x<=(x+ladderX)) and self._climb==1:            
                self._climbingBarrel=True
            else:
                self._climbingBarrel=False
            if self._climbingBarrel:
                #Funzione per animare i barili che rotolano
                self.changeSprite()
                #Funzione per permettere al barile di scendere
                self.barrelDescent(y,ladderY)
                    
        arena_w,arena_h=arena.size()

        #se il barile arriva ai bordi rimbalzano
        if(self._x+self._dx >= arena_w-self._w):
            self._dx=-self._speed

        if(0 >= self._x+self._dx):
            self._dx=self._speed
        
        #Funzione per infuocare il barile
        self.onFireBarrel(firebarrel,ladder,arena)

        self._x=(self._x+self._dx)
        self._y=self._y+self._dy
        self._dy+=1

        return

    def roll(self):
        if self._animation==0:
            g2d.draw_image_clip("donkey-kong.png", self.pos(), (66, 258), (15, 12))
            self._animation+=1
        elif self._animation==1:
            g2d.draw_image_clip("donkey-kong.png", self.pos(), (81,258), (15, 12))
            self._animation+=1
        elif self._animation==2:
            g2d.draw_image_clip("donkey-kong.png", self.pos(), (66,269), (15, 12))
            self._animation+=1
        elif self._animation==3:
            g2d.draw_image_clip("donkey-kong.png", self.pos(), (81,270), (15, 12))
            self._animation+=1

        if self._animation==4:
            self._animation=0
            
    def changeSprite(self):
        if self._animationDown<3:
            g2d.draw_image_clip("donkey-kong.png",self.pos(),(95,258),(16,11))
            self._animationDown+=1
        elif 3<= self._animationDown < 6:
            g2d.draw_image_clip("donkey-kong.png",self.pos(),(95,269),(16,11))
            self._animationDown+=1
            
        if self._animationDown == 6:
            self._animationDown = 0
    
    def onFireBarrel(self,firebarrel,ladder,arena):
        #Barili al bordo muoiono
        if firebarrel:
            fire =random.choice([-1,1])
            if fire == 1:
                g2d.draw_image_clip("donkey-kong.png",self.pos(),(160,224),(16,14))
                self._onFire = True
                self._dx = self._speed
            elif fire == -1:
                arena.kill(self)

        #Risalita barile
        if self._onFire:
            if ladder:
                x,y = ladder.pos()
                ladderX,ladderY = ladder.size()
                
                #controllo che il barile infuocato si arrampichi su una ladder diversa da quella precedente e nel caso decide randomicamente di arrampicarsi
                if(self._dimLadderX!=x) or (self._dimLadderX==184 and y==86):
                    self._dimLadderX=x
                    self._dimSelLadderX=ladderX
                    self._climb=random.choice([-1,1])

                #Sale le scale in modo casuale
                if self._y > y-self._h and (x+((ladderX//2)-self._w//2)<=self._x+self._w//2) and self._climb==1:
                    self._climbingBarOnf=True
                else:
                    self._climbingBarOnf=False
                
                #Sale le scale
                if self._climbingBarOnf and self._y>y-self._h:
                    self._upwardDirection = not self._upwardDirection
                    self._dy = -self._speed
                    self._dx=0
                    
                    if (self._y < y):#se la y del barile infuocato è minore di quella della ladder,è arrivato in cima e smette di arrampicarsi
                        self._climbingBarOnf = False
                        if self._upwardDirection:
                            self._dx = self._speed
                            g2d.draw_image_clip("donkey-kong.png",self.pos(),(160,224),(16,14))
                        else:
                            self._dx = -self._speed
                            g2d.draw_image_clip("donkey-kong.png",self.pos(),(135,224),(16,14))
        
        #Infuochiamo il barile
        if self._onFire:
            if self._descendDirection:
                g2d.draw_image_clip("donkey-kong.png",self.pos(),(160,224),(16,14))
            else:
                g2d.draw_image_clip("donkey-kong.png",self.pos(),(135,224),(16,14))
    
    def barrelDescent(self,y,ladderY):
        self._descendDirection = not self._descendDirection #cambio la direzione
        self._dy=self._speed
        self._dx=0
        if not(self._y+self._dy < (y+ladderY-2*self._h-self._dy)):#se il barile è arrivato in fondo alla sclaa smette di arrampicarsi
            self._climbingBarrel = False
            if self._descendDirection:
                self._dx = self._speed
            else:
                self._dx = -self._speed
    
    def pos(self):
        return self._x, self._y

    def size(self):
        return self._w, self._h

    def sprite(self):
        return 0,20

class FireBarrel(Actor):
    def __init__(self):
        self._x, self._y = 15,223
        self._w, self._h = 10,25
        self._animation = 0

    def move(self,arena):
        if self._animation < 6:
            g2d.draw_image_clip("donkey-kong.png",self.pos(),(143,255),(17,25))
            self._animation+=1
        elif 6<= self._animation < 12:
            g2d.draw_image_clip("donkey-kong.png",self.pos(),(124,255),(17,25))
            self._animation+=1
            
        if self._animation == 12:
            self._animation = 0

    def pos(self):
        return self._x, self._y

    def size(self):
        return self._w, self._h

    def sprite(self):
        return 0,20

class CheckVictory(Actor):
    def __init__(self):
        self._x, self._y = 92,0
        self._w, self._h = 10,56

    def move(self, arena):
        return

    def pos(self):
        return self._x, self._y
    
    def size(self):
        return self._w, self._h
    
    def sprite(self):
        return 0,20

class BounceGame(Arena):
    def __init__(self,size,m,b,fb,v):
        super().__init__(size)
        self.spawn(m)
        self.spawn(b)
        self.spawn(fb)
        self.spawn(v)

    def victory():
        g2d.alert("VICTORY!!")
        g2d.close_canvas()

    def lose(self):
        self.kill(m)
        g2d.alert("GAME OVER!!")
        g2d.close_canvas()

m = Mario((0,240))
b = Barrel((50,74))
fb = FireBarrel()
v = CheckVictory()

class GUI:
    def __init__(self):
        self._game = BounceGame((224,256),m,b,fb,v)
        g2d.init_canvas(self._game.size(),2)

        #Leggiamo da file di testo le piattaforme e le scale
        contents=[]
        with open("piattaforme.txt") as file:
                for line in file:
                    pattern=r"(\w+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)"
                    contents.append(re.findall(pattern,line))

        map_elements=[]
        for i in contents:
            for j in i:
                map_elements.append(j)

        #Creazione scale e piattaforme
        elements = []
        for i in range(len(map_elements)):
            elements.append(map_elements[i])
            row=elements[i]
            string=""
            pos1,pos2,pos3,pos4=0,0,0,0
            for j in range(len(row)):
                if j==0:
                    string=row[j]
                elif j==1:
                    pos1=int(row[j])
                elif j==2:
                    pos2=int(row[j])
                elif j==3:
                    pos3=int(row[j])
                elif j==4:
                    pos4=int(row[j])
            if string == "Platform":
                self._game.spawn(Platform((pos1,pos2),(pos3,pos4)))
            elif string == "Ladder":
                self._game.spawn(Ladder((pos1,pos2),(pos3,pos4)))

        g2d.main_loop(self.tick)

    def tick(self):
        g2d.clear_canvas()
        #Creazione delle piattaforme, delle scale e degli elements con cui interagire
        for a in self._game.actors():
            if isinstance(a, Ladder):
                g2d.set_color((0,255, 0))
            else:
                g2d.set_color((255,0, 0))
            g2d.draw_rect(a.pos(), a.size())
        
        #Funzione per la creazione dei character immobili
        self.character()

        #Animazione dei barili che rotolano
        for a in self._game.actors():
            if isinstance(a, Barrel):
                Barrel.roll(a)
        
        #Funzione che genera casualmente i barili
        self.barrelGeneration()

        self._game.tick(g2d.current_keys())
        
    def character(self):
        #Creazione dei character immobili nel gioco
        g2d.draw_image("donkey-kong-bg.png",(0,0))
        posDK = (20,50)
        g2d.draw_image_clip("donkey-kong.png",posDK,(252,150),(46,36))
        posPeach = (88,33)
        g2d.draw_image_clip("donkey-kong.png",posPeach,(182,125),(18,23))
        posb1=(1,66)
        g2d.draw_image_clip("donkey-kong.png",posb1,(113,263),(10,25))
        posb2=(11,66)
        g2d.draw_image_clip("donkey-kong.png",posb2,(113,263),(10,25))
        posb3=(1,50)
        g2d.draw_image_clip("donkey-kong.png",posb3,(113,263),(10,25))
        posb4=(11,50)
        g2d.draw_image_clip("donkey-kong.png",posb4,(113,263),(10,25))
        
    def barrelGeneration(self):
        #Generiamo in modo casuale i barili
        n = random.randrange(0,100)
        if n==50:
            barrel = Barrel((50,74))
            self._game.spawn(barrel)

class Wall(Actor):
    def __init__(self, pos, size):
        self._x,self._y = pos
        self._size = size

    def move(self, arena):
        return

    def pos(self):
        return (self._x,self._y)

    def size(self):
        return self._size

    def sprite(self):
        return None

class Platform(Wall): pass
class Ladder(Wall): pass

if __name__ == "__main__":
    import g2d
    gui = GUI()