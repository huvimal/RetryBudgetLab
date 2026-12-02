from common import *

def execute(outcomes,budget,maximum=5):
    clock=0.;attempts=[]
    for i,outcome in enumerate(outcomes[:maximum]):
        backoff=0 if i==0 else min(.2*2**(i-1),1)
        if clock+backoff+.5>budget:break
        clock+=backoff+.5;attempts.append(outcome)
        if outcome in ('success','permanent'):break
    return {'attempts':attempts,'elapsed_simulated':clock,'success':bool(attempts and attempts[-1]=='success')}
def run():
    cases=[{'name':'transient','result':execute(['transient','transient','success'],3)},
           {'name':'tight_deadline','result':execute(['transient']*5,1.1)},
           {'name':'permanent','result':execute(['permanent','success'],5)},
           {'name':'no_budget','result':execute(['success'],.1)}]
    return {'cases':cases,'checks':[check(len(cases[2]['result']['attempts'])==1,'Permanent failure never retried'),check(not cases[3]['result']['attempts'],'Insufficient deadline prevents attempt'),check(cases[0]['result']['success'],'Transient sequence recovers within budget')],
            'scope':'Bounded retry/backoff state-machine simulation with fixed half-second attempts. No actual HTTP transport, jitter experiment or external side effects.'}
