"""Run python -m benchmarks.hand_complexity.
Counts are explicit expression-tree operations, not human performance.
Inputs are preencoded; outputs use native representation unless noted.
No weighting of transcendental versus basic arithmetic is assumed.
"""
import json
import math
from collections import Counter

def op(name,*args):
    return (name,*args)

def count(expr):
    if not isinstance(expr,tuple):
        return Counter()
    c=Counter({expr[0]:1})
    for child in expr[1:]:
        c.update(count(child))
    return c

def evaluate(expr,env):
    if not isinstance(expr,tuple):
        return env[expr] if isinstance(expr,str) else expr
    name,*args=expr
    v=[evaluate(a,env) for a in args]
    return {"add":lambda:a_add(v),"sub":lambda:v[0]-v[1],
            "mul":lambda:v[0]*v[1],"div":lambda:v[0]/v[1],
            "pow":lambda:v[0]**v[1],"sqrt":lambda:math.sqrt(v[0]),
            "exp":lambda:math.exp(v[0]),"log":lambda:math.log(v[0]),
            "atan2":lambda:math.atan2(*v)}[name]()

def a_add(v):
    return sum(v)

def report():
    env={"m":2.,"lm":math.log(2),"two":2.,"ltwo":math.log(2),
         "a":2.,"b":3.,"c":5.,"la":math.log(2),"lb":math.log(3),"lc":math.log(5),
         "x":3.,"y":4.,"lx":math.log(3),"ly":math.log(4),"k":3.,"lk":math.log(3)}
    cases=[
      ("isotope ratio",op("sqrt",op("div",1,"m")),op("mul",-.5,"lm")),
      ("LJ equilibrium",op("pow","two",op("div",1,6)),op("div","ltwo",6)),
      ("Coulomb scaling",op("pow","two",3),op("mul",3,"ltwo")),
      ("sum of magnitudes",op("add",op("add","a","b"),"c"),
       op("log",op("add",op("add",op("exp","la"),op("exp","lb")),op("exp","lc")))),
      ("orthogonal interference magnitude",op("sqrt",op("add",op("pow","x",2),op("pow","y",2))),
       op("mul",.5,op("log",op("add",op("exp",op("mul",2,"lx")),op("exp",op("mul",2,"ly")))))),
      ("constant scaling",op("mul","k","x"),op("add","lk","lx"))]
    out=[]
    for name,c,q in cases:
        v=evaluate(c,env); w=math.exp(evaluate(q,env))
        out.append(dict(problem=name,ordinary=dict(count(c)),qnns=dict(count(q)),
                        ordinary_total=sum(count(c).values()),qnns_total=sum(count(q).values()),
                        ordinary_value=v,decoded_qnns=w,absolute_error=abs(v-w)))
    return out

if __name__=="__main__":
    print(json.dumps(report(),indent=2))
