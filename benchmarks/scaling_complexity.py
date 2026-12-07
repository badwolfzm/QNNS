"""Exact symbolic scaling comparison; not a human performance measurement."""
import json
import math
from fractions import Fraction
from qnns.symbolic import Monomial

def report():
    x,y=map(Monomial.variable,("x","y"))
    rows=[]
    for n in (1,2,4,8,16,32,64,128):
        m=Monomial()
        for _ in range(n):
            m=m*x*x/y
        assert m==x**(2*n)/y**n
        c=m.counts()
        # Both notations use the same factored expression: (x*x/y)^n.
        # For n=1 omit outer power/multiplication. Preencoded inputs.
        ordinary=2+int(n!=1)
        logarithmic=2+int(n!=1)
        values={"x":1.02,"y":1.01}
        logs={k:math.log(v) for k,v in values.items()}
        a=(values["x"]**2/values["y"])**n
        b=math.exp(m.log_value(logs))
        rows.append(dict(repetitions=n,uncompressed_combines=3*n,
                         canonical_terms=c["terms"],
                         ordinary_factored_ops=ordinary,
                         log_factored_ops=logarithmic,
                         ordinary_common_io_ops=ordinary,
                         log_common_io_ops=logarithmic+3,
                         ordinary_expression=f"(x^2/y)^{n}",
                         log_expression=f"{n}(2X-Y)",
                         relative_error=abs(a-b)/a))
    return rows

if __name__=="__main__":
    print(json.dumps(report(),indent=2))
