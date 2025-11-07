# The if and elif will call the functions and properties for each time of day and status
# On mouse press will open a lable that says something abou the time of day you will be going to
# On mouse release will change the day
# 


app.background=rgb(182,163,143)
MrMan = Circle(-50, 200, 1)

roofTopLeft = Line (-50,55,55,-20,lineWidth=50,fill="saddleBrown")
roofMiddleLeft = Line (-50,100,100,-20,lineWidth=15,fill='rosyBrown')
roofBottomLeft = Line (-50,115,115,-20,lineWidth = 15, fill='sienna')
        
roofTopRight = Line(450,55,345,-20,lineWidth=50,fill="saddleBrown")
roofMiddleRight = Line(450,100,300,-20,lineWidth=15,fill='rosyBrown')
roofBottomRight = Line (450,115,285,-20,lineWidth=15,fill='sienna')

#These are the Window things
Outside = Rect (65,130,270,150,fill='midnightBlue', border = "silver",borderWidth = 12)

Pot1 = Polygon (190,276,170,276,160,250,200,250,fill="peru", visible = False)
Pot2 = Line(190,276,170,276,fill='sienna', visible = False)
FlowerStem = Line(180,250,180,230,fill=rgb(129,84,56),lineWidth=6, visible = False)
LittleFlower = Circle (180,230,15,fill='lightPink', visible = False)

#rug and other things on the floor including the floor itself
Rect(0,325,400,80,fill=rgb(158,129,110))
Line (0,350,400,350,fill=rgb (103,73,40),opacity = 50)
Line (0,375,400,375,fill= rgb (103,73,40),opacity = 50)
rug= Oval (200,400,350,95,fill="white",visible=False)

#The bed frame
Line(70,360,70,270,fill='saddleBrown', lineWidth = 8)
Line(360,360,360,270,fill='saddleBrown', lineWidth = 8)

Line(350,420,350,330,fill='saddleBrown', lineWidth = 8)
Line(50,420,50,330,fill='saddleBrown', lineWidth = 8)
Line(70,300,360,300,fill='saddleBrown', lineWidth = 15)


#The matress
matress1 = Rect(70,300,280,50,fill='gainsboro',visible=False)
matress2 = Oval(65,330,25,36,fill='gainsboro',visible=False)
matress3 = Oval(350,315,10,24,fill='gainsboro',visible=False)

Line(70,300,50,340,fill='saddleBrown', lineWidth = 10)
Line(350,350,360,300,fill='saddleBrown', lineWidth = 10)

Line(50,350,350,350,fill='saddleBrown', lineWidth = 15)

#Blankets
blanket1= Polygon(65,295,55,322,63,340,55,366,137,359,230,373,260,361,326,367,344,333,360,300,228,293,132,303,fill='darkolivegreen',visible=False)
bw1=Polygon(137,359,99,334,113,335,fill=rgb(75,97,37),visible=False)
bw2=Polygon(55,322,96,317,132,303,114,314,93,323,fill=rgb(75,97,37),visible=False)
bw3=Polygon(230,373,266,342,260,361,fill=rgb(75,97,37),visible=False)
bw4=Polygon(228,293,211,314,172,324,233,318,fill=rgb(75,97,37),visible=False)
bw5=Polygon(322,309,327,329,339,315,fill=rgb(75,97,37),visible=False)
p=Polygon(355,302,336,301,304,305,295,344,325,345,344,342,fill=rgb(105,125,33),visible=False)
pw1=Polygon(355,302,339,315,343,320,fill=rgb(75,97,37),visible=False)


def blanketTime(visible):
    blanket1.visible=visible
    bw1.visible=visible
    bw2.visible=visible
    bw3.visible=visible
    bw4.visible=visible
    bw5.visible=visible
    p.visible=visible
    pw1.visible=visible
    
#Picture frames, pictures
pf1 = Rect (110,45,30,25,fill='dimgray', visible=False)
pff1 = Rect (115,50,20,15,fill='whitesmoke', visible=False)
pct1 = Rect (115,50,20,15,fill=gradient('darkorange','crimson',start='top'),visible=False)
pf2 = Rect (110,80,30,30,fill='darkgray',visible=False)
pff2 = Rect (115,85,20,20,fill='whitesmoke',visible=False)
pct2 =Rect (115,85,20,20,fill=gradient('royalblue','indigo','purple','mediumvioletred',start='top'),visible=False)
pf3 = Rect (50,45,50,65, fill='lightslategray',visible=False)
pff3 = Rect (60,55,30,45,fill='whitesmoke',visible=False)
pct3 = Rect (60,55,30,45,fill=gradient('darkcyan','lightseagreen','mediumturquoise','darkturquoise',start='bottom-left'),visible=False)
pf4 = Rect (250,45,80,65, fill ='slategray',visible=False)
pff4 = Rect (260,55,60,45,fill='whitesmoke',visible=False)
pct4 = Rect (260,55,60,45,fill=gradient('midnightblue','red','darkorange','orange','wheat',start='bottom-right'),visible=False)

def Pictureframes (on):
        pf1.visible=on
        pf2.visible=on
        pf3.visible=on
        pf4.visible=on

def Picturewait (on):
        pff1.visible=on
        pff2.visible=on
        pff3.visible=on
        pff4.visible=on
        
def Picturefill (on):
        pct1.visible=on
        pct2.visible=on
        pct3.visible=on
        pct4.visible=on
        
#The clock
roomClock = Circle(200,70,40,fill = 'WhiteSmoke', border = "dimgrey", borderWidth = 3)
Circle ( 200,70,3,fill='dimgrey')
Line (200,35,200,55,fill='dimgrey')
Line (235,70,215,70,fill='dimgrey')
Line (200,85,200,105,fill='dimgrey')
Line (165,70,185,70,fill='dimgrey')

hand1 = Line (200,70,200,40)
hand2 = Line (200,70,200,55)
roomClock.buildness=0

tra=Rect(0,0,400,400,visible=False)
traL=Label('time travel time~',200,200,visible=False,fill='white',size=50)

def onMousePress (mouseX,mouseY):
    MrMan.centerX = mouseX
    MrMan.centerY = mouseY
    if (MrMan.hitsShape(roomClock) == True):
        tra.visible=True
        traL.visible=True

def onMouseRelease(mouseX,mouseY):
    MrMan.centerX = mouseX
    MrMan.centerY = mouseY
    
    if (MrMan.hitsShape(roomClock) == True):
        hand1.x2=220
        hand1.y2=90
        hand2.x2=220
        tra.visible=False
        traL.visible=False
        roomClock.buildness+=1
        matress1.fill='gainsboro'
        matress2.fill='gainsboro'
        matress3.fill='gainsboro'
    else:
        Label ('Hit the clock!',200,15)
        
        
    if roomClock.buildness==1:
            matress2.visible=True
            matress1.visible=True
            matress3.visible=True
            Outside.fill=rgb(0,123,167)
            Pot1.visible=True
            Pot2.visible=True
            matress1.fill='gainsboro'
            matress2.fill='gainsboro'
            matress3.fill='gainsboro'
            Pictureframes (True)
            Picturewait (True)

    elif roomClock.buildness==2:
            matress2.visible=True
            matress1.visible=True
            matress3.visible=True
            Pot1.visible=True
            Pot2.visible=True
            FlowerStem.visible=True
            LittleFlower.visible=True
            hand1.x2=180
            hand1.y2=90
            hand2.y2=75
            hand2.x2=225
            Outside.fill='skyblue'
            blanketTime(True)
            matress1.fill='darkslategray'
            matress2.fill='darkslategray'
            matress3.fill='darkslategray'
            rug.visible=True
            Picturewait (False)
            Picturefill (True)

    else:
            matress2.visible=False
            matress1.visible=False
            matress3.visible=False
            Pot1.visible=False
            Pot2.visible=False
            FlowerStem.visible=False
            LittleFlower.visible=False
            roomClock.buildness=0
            hand1.x2=200
            hand1.y2=40
            hand2.x2=200
            hand2.y2=55
            Outside.fill='midnightblue'
            blanketTime(False)
            rug.visible=False      
            Pictureframes (False)
            Picturewait (False)
            Picturefill (False)
