import argparse
def completion(starts: int,finished: int) -> float|None:
    if starts<0 or finished<0 or finished>starts: raise ValueError("Invalid counts")
    return round(100*finished/starts,2) if starts else None
def main():
    p=argparse.ArgumentParser()
    p.add_argument("starts",type=int);p.add_argument("finished",type=int)
    a=p.parse_args();print({"completion_pct":completion(a.starts,a.finished)})
if __name__=="__main__": main()
