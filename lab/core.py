import math,random
def deriv(state,k,loss):
    a,b=state
    return (-k*(a-b),k*(a-b)-loss*b)
def add(a,b,h):return tuple(x+h*y for x,y in zip(a,b))
def step(x,h,k,loss):
    s1=deriv(x,k,loss);s2=deriv(add(x,s1,h/2),k,loss);s3=deriv(add(x,s2,h/2),k,loss);s4=deriv(add(x,s3,h),k,loss)
    return tuple(v+h*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(x,s1,s2,s3,s4))
def integrate(k,loss,h,tmax,initial):
    n=math.ceil(tmax/h)
    h=tmax/n
    x=initial
    result=[{"t":0,"a":x[0],"b":x[1],"sum":sum(x)}]
    for i in range(n):
        x=step(x,h,k,loss)
        result.append({"t":(i+1)*h,"a":x[0],"b":x[1],"sum":sum(x)})
    return result
def run(payload):
    k,loss,h,tmax=(float(payload.get(key,default)) for key,default in [("exchange",.4),("loss",.12),("step",.1),("horizon",10)])
    if not (0<=k<=2 and 0<=loss<=2 and .01<=h<=.25 and .1<=tmax<=30):raise ValueError("Parameter outside synthetic experiment bounds")
    initial=(1.,0.)
    coarse=integrate(k,loss,h,tmax,initial);fine=integrate(k,loss,h/2,tmax,initial)
    rng=random.Random(19)
    endpoints=sorted(integrate(max(0,k*(1+rng.gauss(0,.12))),loss,h,tmax,initial)[-1]["b"] for _ in range(60))
    return {"synthetic":True,"trajectory":coarse,"endpoint_step_error":abs(coarse[-1]["b"]-fine[-1]["b"]),"endpoint_b_sensitivity_interval":[endpoints[3],endpoints[56]],"conservation_drift":max(abs(v["sum"]-1) for v in coarse) if loss==0 else None,"qualification":"Dimensionless mathematical toy, not a patient simulation"}
