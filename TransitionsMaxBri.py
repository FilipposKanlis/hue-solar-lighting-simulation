import time
from phue import Bridge
b = Bridge("ip")

groups=[[10], [6,4], [1,5,7], [9], [8]]

#timer=0
#totalStep=95
#if timer == 0:

#k is 1 for 100% brightness and 0.7 for 70% for example 
k=1


#speed controlls the day cycle duration
#speed=1 for day duration ~90sec
#1.5 for 60sec
#2 for 45sec
#3 for 30sec
speed=2




start = time.time()
gr0state=0
gr1state=0
gr2state=0
gr3state=0
gr4state=0
timerprev=0

def init():
    global start, gr0state, gr1state, gr2state, gr3state, gr4state, timerprev
    start = time.time()
    gr0state=0
    gr1state=0
    gr2state=0
    gr3state=0
    gr4state=0
    #b.set_light(groups[0],{'on':True, 'bri':0, 'sat':255, 'hue':50000})
    #b.set_light(groups[1],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/2000)})
    #b.set_light(groups[2],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/4000)})
    #b.set_light(groups[3],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/6500)})
    #b.set_light(groups[4],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/4000)})
    b.set_light(groups[0],{'on':False})
    b.set_light(groups[1],{'on':False})
    b.set_light(groups[2],{'on':False})
    b.set_light(groups[3],{'on':False})
    b.set_light(groups[4],{'on':False})
    timerprev=start
    print("Init ok")
    

init()

while True:
    timer=time.time()-start
    # if int(time.time()-timerprev)>=1:
    #     print(int(timer))
    #     timerprev=time.time()

    if timer > 96*1/speed:
        init()
        timer=time.time()-start

    #group0
    if timer > 0*1/speed and gr0state==0:
        b.set_light(groups[0],{'on':True, 'bri':0, 'sat':255, 'hue':50000})
        b.set_light(groups[0],{'bri':min(255,int(35*2.55*k)), 'hue':60000, 'transitiontime':int(40*1/speed)})
        gr0state=1
    if timer > 40/5*1/speed and gr0state==1:
        b.set_light(groups[0],{'bri':min(255,int(40*2.55*k)), 'hue':2000})
        b.set_light(groups[0],{'bri':min(255,int(50*2.55*k)), 'hue':3000, 'transitiontime':int(20*1/speed)})
        gr0state=2
    if timer > (20+40)/5*1/speed and gr0state==2:
        b.set_light(groups[0],{'bri':min(255,int(50*2.55*k)), 'ct':int(1e6/2000)})
        b.set_light(groups[0],{'bri':min(255,int(10*2.55*k)), 'ct':int(1e6/3600), 'transitiontime':int(25*1/speed)})
        gr0state=3
    if timer > (20+40+25)/5*1/speed and gr0state==3:
        b.set_light(groups[0],{'on':False})
        #gr0state=4


    #group1
    if timer > 40/5*1/speed and gr1state==0:
        b.set_light(groups[1],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/2000)})
        b.set_light(groups[1],{'bri':min(255,int(100*2.55*k)), 'ct':int(1e6/4000), 'transitiontime':int(55*1/speed)})  #ct was 6500
        gr1state=1
    if timer > (40+55)/5*1/speed and gr1state==1:
        #b.set_light(groups[1],{'bri':min(255,int(40*2.55*k), 'hue':2000})
        b.set_light(groups[1],{'bri':min(255,int(20*2.55*k)), 'ct':int(1e6/5500), 'transitiontime':int(25*1/speed)})
        gr1state=2
    if timer > (40+55+25)/5*1/speed and gr1state==2:
        b.set_light(groups[1],{'on':False})
        #gr1state=3

    #group2
    if timer > 85/5*1/speed and gr2state==0:
        b.set_light(groups[2],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/4000)})  #ct was 4400
        b.set_light(groups[2],{'bri':min(255,int(100*2.55*k)), 'ct':int(1e6/6000), 'transitiontime':int(60*1/speed)})
        gr2state=1
    if timer > (85+60)/5*1/speed and gr2state==1:
        #b.set_light(groups[1],{'bri':min(255,int(40*2.55*k), 'hue':2000})
        b.set_light(groups[2],{'bri':min(255,int(100*2.55*k)), 'ct':int(1e6/6000), 'transitiontime':int(25*1/speed)}) #ct was 6500
        gr2state=2
    if timer > (225)/5*1/speed and gr2state==2:
        b.set_light(groups[2],{'bri':min(255,int(0*2.55*k)), 'ct':int(1e6/4000), 'transitiontime':int(45*1/speed)})
        gr2state=3
    if timer > (225+45)/5*1/speed and gr2state==3:
        b.set_light(groups[2],{'on':False})
        #gr2state=4

    #group3
    if timer > 205/5*1/speed and gr3state==0:
        b.set_light(groups[3],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/6000)})  #ct was 6500
        b.set_light(groups[3],{'bri':min(255,int(100*2.55*k)), 'transitiontime':int(30*1/speed)})
        gr3state=1
    if timer > (205+30)/5*1/speed and gr3state==1:
        b.set_light(groups[3],{'ct':int(1e6/4000), 'transitiontime':int(35*1/speed)})
        #b.set_light(groups[3],{'bri':min(255,int(100*2.55*k), 'ct':int(1e6/6500), 'transitiontime':int(25*1/speed)})
        gr3state=2
    if timer > (205+30+35)/5*1/speed and gr3state==2:
        b.set_light(groups[3],{'bri':min(255,int(50*2.55*k)), 'ct':int(1e6/2000), 'transitiontime':int(25*1/speed)})
        gr3state=3
    if timer > (205+30+35+25)/5*1/speed and gr3state==3:
        b.set_light(groups[3],{'bri':min(255,int(0*2.55*k)), 'transitiontime':int(55*1/speed)})
        gr3state=4
    if timer > (205+30+35+25+55)/5*1/speed and gr3state==4:
        b.set_light(groups[3],{'on':False})
        #gr3state=5

    #group4
    if timer > 265/5*1/speed and gr4state==0:
        b.set_light(groups[4],{'on':True, 'bri':0, 'sat':255, 'ct':int(1e6/4000)})
        b.set_light(groups[4],{'bri':min(255,int(28*2.55*k)), 'ct':int(1e6/2000), 'transitiontime':int(30*1/speed)})
        gr4state=1
    if timer > (265+30)/5*1/speed and gr4state==1:
        b.set_light(groups[4],{'bri':min(255,int(50*2.55*k)), 'transitiontime':int(35*1/speed)})
        #b.set_light(groups[3],{'bri':min(255,int(100*2.55*k), 'ct':int(1e6/6500), 'transitiontime':int(25*1/speed)})
        gr4state=2
    if timer > (265+30+35)/5*1/speed and gr4state==2:
        b.set_light(groups[4],{'hue':5000})
        b.set_light(groups[4],{'bri':min(255,int(35*2.55*k)), 'hue':1, 'transitiontime':int(20*1/speed)})
        gr4state=3
    if timer > (265+30+35+20)/5*1/speed and gr4state==3:
        b.set_light(groups[4],{'hue':60000})
        b.set_light(groups[4],{'bri':min(255,int(0*2.55*k)), 'hue':50000, 'transitiontime':int(35*1/speed)})
        gr4state=4
    if timer > (265+30+35+20+35)/5*1/speed and gr4state==4:
        b.set_light(groups[4],{'on':False})
        #gr4state=5
    

    if timer > 10*1/speed and timer < 65*1/speed:
        b.set_light([2],'on',False)
    else:
        b.set_light([2],'on',True)
