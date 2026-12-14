"""AI Startup Idea Validator."""
from dataclasses import dataclass

WEIGHTS={"market":0.30,"problem":0.25,"competition_gap":0.20,"revenue":0.15,"feasibility":0.10}

@dataclass
class Idea:
    name:str; market:int; problem:int; competition_gap:int; revenue:int; feasibility:int
    def score(self):
        return round(sum(getattr(self,k)*w for k,w in WEIGHTS.items())*10,1)  # /100
    def verdict(self):
        s=self.score()
        return "Strong - build an MVP" if s>=75 else "Promising - validate more" if s>=55 else "Risky - rethink" if s>=35 else "Weak - pivot"
    def flags(self):
        f=[]
        if self.market<=4: f.append("Market may be too small")
        if self.problem<=4: f.append("Problem is not urgent enough")
        if self.competition_gap<=3: f.append("Crowded market, need a sharp wedge")
        if self.revenue<=4: f.append("Monetisation unclear")
        if self.feasibility<=4: f.append("Hard to build with current resources")
        return f or ["No major red flags"]

def main():
    ideas=[Idea("AI homework helper for regional languages",9,9,7,6,8),
           Idea("Another generic to-do app",6,4,2,3,9),
           Idea("Smart water bottle with app",5,6,5,7,5)]
    for i in sorted(ideas,key=lambda x:-x.score()):
        print(f"{i.name}: {i.score()}/100 - {i.verdict()}")
        for f in i.flags(): print(f"   ! {f}")

if __name__=="__main__":
    main()
