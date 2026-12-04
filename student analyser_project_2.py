sub=["maths","physics","chemistry","english","computer"]
print(sub)
import numpy as np
studentA=np.array([80,75,85,90,95])
studentB=np.array([90,80,75,85,80])
studentc=np.array([70,85,80,75,90])
studentd=np.array([85,90,95,80,75])
name=["studentA","studentB","studentC","studentD"]
print("studentA",studentA)
print("studentB",studentB)
print("studentC",studentc)
print("studentD",studentd)
students=np.stack([studentA,studentB,studentc,studentd])
print("student",students)
# nd the total ,mean,highest,lowest mark in students
total=np.sum(students,axis=1)
mean=np.mean(students,axis=1)
highest=np.max(students)
lowest=np.min(students)
print("total",total)
print("mean",mean)
print("highest",highest)
print("lowest",lowest)
totopindex=np.argmax(total)
totbottomindex=np.argmin(total)
#finding the average mark mean,highest mark lowest mark in each subject
#maths
mathsmarks=students[:,0]
totalmathsmark=np.sum(mathsmarks,axis=0)
averagemathsmark=np.mean(mathsmarks,axis=0)
highestmathsmark=np.max(mathsmarks,axis=0)
mathstopindex=np.argmax(mathsmarks)
lowestmathsmark=np.min(mathsmarks,axis=0)
mathbottomindex=np.argmin(mathsmarks)
print("mathsmarks",mathsmarks)
print("totalmathsmark",totalmathsmark)
print("averagemathsmark",averagemathsmark)
print("highestmathsmark",highestmathsmark)
print("lowestmathsmark",lowestmathsmark)
#physics
physicsmarks=students[:,1]
totalphysicssmark=np.sum(physicsmarks,axis=0)
averagephysicsmark=np.mean(physicsmarks,axis=0)
highestphysicsmark=np.max(physicsmarks,axis=0)
lowestphysicsmark=np.min(physicsmarks,axis=0)
physicstopindex=np.argmax(physicsmarks)
physicsbottomindex=np.argmin(physicsmarks)
print("physicsmarks",physicsmarks)
print("totalphysicssmark",totalphysicssmark)
print("averagephysicsmark",averagephysicsmark)
print("highestphysicsmark",highestphysicsmark)
print("lowestphysicsmark",lowestphysicsmark)

#chemistry
chemistrymarks=students[:,2]
totalchemistrymark=np.sum(chemistrymarks,axis=0)
averagechemistrymark=np.mean(chemistrymarks,axis=0)
highestchemistrymark=np.max(chemistrymarks,axis=0)
lowestchemistrymark=np.min(chemistrymarks,axis=0)
chemistrytopindex=np.argmax(chemistrymarks)
chemistrybottomindex=np.argmin(chemistrymarks)
print("chemistrymarks",chemistrymarks)
print("totalchemistrymark",totalchemistrymark)
print("averagechemistrymark",averagechemistrymark)
print("highestchemistrymark",highestchemistrymark)
print("lowestchemistrymark",lowestchemistrymark)
#english
englishmarks=students[:,3]
totalenglishmark=np.sum(englishmarks,axis=0)
averageenglishmark=np.mean(englishmarks,axis=0)
highestenglishmark=np.max(englishmarks,axis=0)
lowestenglishmark=np.min(englishmarks,axis=0)
englishtopindex=np.argmax(englishmarks)
englishbottomindex=np.argmin(englishmarks)
print("englishmarks",englishmarks)
print("totalenglishmark",totalenglishmark)
print("averageenglishmark",averageenglishmark)
print("highestenglishmark",highestenglishmark)
print("lowestenglishmark",lowestenglishmark)
#computer
computermarks=students[:,4]
totalcomputermark=np.sum(computermarks,axis=0)
averagecomputermark=np.mean(computermarks,axis=0)
highestcomputermark=np.max(computermarks,axis=0)
lowestcomputermark=np.min(computermarks,axis=0)
computertopindex=np.argmax(computermarks)
computerbottomindex=np.argmin(computermarks)
print("computermarks",computermarks)
print("totalcomputermark",totalcomputermark)
print("averagecomputermark",averagecomputermark)
print("highestcomputermark",highestcomputermark)
print("lowestcomputermark",lowestcomputermark)
print("student who scored ver well",total)
print("student who s scored ver well", name[totopindex])
print("student who scored lowest", name[totbottomindex])
print("student who scored ver well",mean)
print("stident who scored highest",highest)
print("student who scored lowest",lowest)
print("studenr who scored best in maths",highestmathsmark)
print("studenr who scored  lowest in mathss",lowestmathsmark)
print("studenr who scored best in physics",highestphysicsmark)
print("studenr who scored  lowest in physics",lowestphysicsmark)
print("studenr who scored best in chemistry",highestchemistrymark)
print("studenr who scored  lowest in chemistry",lowestchemistrymark)
print("studenr who scored best in english",highestenglishmark)
print("studenr who scored  lowest in english",lowestenglishmark)
print("studenr who scored best in computer",highestcomputermark)
print("studenr who scored  lowest in computer",students[computerbottomindex])
print("studenr who scored best in maths",name[mathstopindex])
print("studenr who scored best in physics",name[physicstopindex])
print("studenr who scored best in chemistry",name[chemistrytopindex])
print("studenr who scored best in english",name[englishtopindex])
print("studenr who scored best in computer",name[computertopindex])
print("studenr who scored  lowest in maths",name[mathbottomindex])
print("studenr who scored  lowest in physics",name[physicsbottomindex])
print("studenr who scored  lowest in chemistry",name[chemistrybottomindex])
print("studenr who scored  lowest in english",name[englishbottomindex])
print("studenr who scored  lowest in computer",name[computerbottomindex])
#ranking
ranking=np.argsort(total)[::-1]
print("ranking of students",ranking)
for i in range(len(ranking)):
    print("ranking",i+1,"-",name[ranking[i]])
# mathranking
mathsranking=np.argsort(mathsmarks)[::-1]
print("ranking of students in maths",mathsranking)
for i in range(len(mathsranking)):
    print("ranking",i+1,"-",name[mathsranking[i]])
#physics ranking
physicsranking=np.argsort(physicsmarks)[::-1]
print("ranking of students in physics",physicsranking)
for i in range(len(physicsranking)):
    print("ranking",i+1,"-",name[physicsranking[i]])
#chemistry ranking
chemistryranking=np.argsort(chemistrymarks)[::-1]
print("ranking of students in chemistry",chemistryranking)
for i in range(len(chemistryranking)):
    print("ranking",i+1,"-",name[chemistryranking[i]])
#english ranking
englishranking=np.argsort(englishmarks)[::-1]
print("ranking of students in english",englishranking)
for i in range(len(englishranking)):
    print("ranking",i+1,"-",name[englishranking[i]])
#computer ranking
computerranking=np.argsort(computermarks)[::-1]
print("ranking of students in computer",computerranking)
for i in range(len(computerranking)):
    print("ranking",i+1,"-",name[computerranking[i]])