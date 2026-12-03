from json import*
import os,re
w=lambda t:re.findall(r'\w+',t)
g=lambda t:[x for x in w(t)if x!='I'and x[0].isupper()]
o=os.listdir('/input')[0]
n,m,h,s=load(open('/input/'+o)).values()
v={x.lower() for x in w(s)if len(x)>2}
r=[]
for l in h:
 if l[0]=='u'and any(len(x)>2 and x.lower() in v for x in w(l[6:])):r+=[x for x in g(l[6:])if x not in r]
T='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
y=n+', '+T[T.index(m)+1]+'!'
if r:y+=' '+' '.join(r)
y+=' again'
print(dumps({'reply':y,'remember':sorted({*g(s)})}),file=open('/output/'+o[:-2]+'out','w'))
