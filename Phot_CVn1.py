import statistics as s
import math
import random as ra
import matplotlib.pyplot as plt
n=0
w=[]
f1=open("cvn1_justin1_phot.txt","r")
f2=open("CVn1_phot_random3.txt","w")
data=f1.readlines()
print(len(data))
for i in range(len(data)):
    data[i]=data[i].split()
for i in data:    
   k=float(i[4])
   d=k*((math.pi)/10800)*218
   u=str(d)
   if float(i[10])>ra.random():
       f2.write(u+"\n")
       n=n+1
       w.append(d)
print(n)
print(s.median(w))
f1.close()
f2.close()
