"""Tallis, the Eighth Tune (Parker's Psalter, 1567): what does the canon have to satisfy?
Notes typed from Benjamin Maloney's edition (York, 2025), pp. 16-17: tenor (leads) and meane (follows)."""
P={'D':2,'E':4,'F':6,'G':7,'A':9,'B':11,'C':12,'d':14}   # F means F sharp; C and d are above B
tenor="GGFG GAAB GGFG GAAB GCCB BAAG GCCB BAAG dCAB BAAG dCAB BAAG DEFG BAAG DEFG BAAG".split()
meane="DDDD GGFG GAAB GGFG GAAB GCCB BAAG GCCB BAAG dCAB BAAG dCAB BAAG DEFG BAAG DEFG".split()
print("follower is the leader four notes late:",meane[1:]==tenor[:-1])
pairs=sorted({tuple(sorted(x)) for x in zip(tenor[1:],tenor)})
print(len(set(tenor)),"different groups;",len(pairs),"different pairs ever meet")
name={0:'unison',2:'2nd',3:'3rd',4:'3rd',5:'4th',7:'5th',8:'6th',9:'6th'}
for a,b in pairs:
    print(a,b,[name[abs(P[x]-P[y])%12] for x,y in zip(a,b)])
print("GAAB reversed is",'GAAB'[::-1])
