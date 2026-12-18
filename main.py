import argparse
from forgeai.pipeline import build

def main():
    p=argparse.ArgumentParser(description="ForgeAI - The Agent That Builds Agents | Aryan Sharma")
    sp=p.add_subparsers(dest="cmd",required=True)
    b=sp.add_parser("build"); b.add_argument("--brief",required=True); b.add_argument("--docs",required=True); b.add_argument("--out",required=True); b.add_argument("--non-interactive",action="store_true")
    sp.add_parser("demo")
    a=p.parse_args()
    if a.cmd=="build": print(f"Final score: {build(a.brief,a.docs,a.out):.1%}")
    else:
        s1=build("I need an assistant that answers HR policy questions for shore staff, including leave, travel and conduct.","demos/hr_policy/docs","demo_runs/hr_policy")
        s2=build("I need a procurement assistant that answers marine spare part, supplier, stock and price questions and can calculate totals.","demos/procurement/docs","demo_runs/procurement")
        print(f"HR demo={s1:.1%}; Procurement demo={s2:.1%}")
if __name__=="__main__": main()
