import sys,cv2;sys.path.insert(0,'../engine')
from thumb16 import overlay,glow
img=cv2.cvtColor(cv2.imread(sys.argv[1]),cv2.COLOR_BGR2RGB)
img=glow(img,975,486,190,(255,180,95),.6)
overlay(img,"WHO'S KNOCKING","AT MIDNIGHT?",sys.argv[2],accent='MIDNIGHT?',pos='bc',circle=(975,486,168),
        sfx=[('KNOCK!',735,300,14),('KNOCK!',1215,290,-12),('KNOCK!',1200,655,9)])
