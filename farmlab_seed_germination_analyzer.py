import math,statistics
def analyse(counts,seeds=100):
    total=sum(counts); pct=total/seeds*100
    mgt=sum((i+1)*c for i,c in enumerate(counts))/total if total else 0
    speed=sum(c/(i+1) for i,c in enumerate(counts))
    return pct,mgt,speed
if __name__=="__main__":
    lots={"Lot A":[0,4,18,32,24,10,4],"Lot B":[0,1,8,20,28,18,9],"Lot C":[2,12,30,28,12,4,1]}
    pcts=[]
    for name,counts in lots.items():
        pct,mgt,speed=analyse(counts); pcts.append(pct)
        print(f"{name}: germination {pct:.0f}%  mean time {mgt:.2f} d  speed index {speed:.1f}  {'PASS' if pct>=85 else 'below 85% standard'}")
    print(f"Across lots: mean {statistics.mean(pcts):.1f}% sd {statistics.pstdev(pcts):.1f} CV {statistics.pstdev(pcts)/statistics.mean(pcts)*100:.1f}%")
    print("Best lot:",max(lots,key=lambda k:analyse(lots[k])[0]))
