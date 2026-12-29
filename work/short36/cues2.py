import json,render2 as Q
v,vi=Q.v,Q.vi
c=[x for x in json.load(open('cues.json')) if x[1]<11.7]
c+=[["swish",Q.C0-.02,.25],["stretch",v('strong')-.05,.28],["pec_bounce",v('strong'),.4],["pec_bounce",v('abs',3),.4],["pec_bounce",v('get'),.45],["es_squeak",v('fat',2),.35],["boing",v('covering',2),.25],
["swish",Q.C1,.3],["es_squeak",Q.C1+.28,.2],["es_swish",v('might',2)+.04,.22],["es_swish",v('never')+.02,.22],["es_error",v('see',2)+.05,.22],
["swoosh_up",Q.D0,.35],["pop_soft",v('two')-.03,.45],["pop_soft",v('things'),.3],
["es_swish",v('first')+.12,.4],["pop_soft",v('make')-.04,.3],["stretch",v('bigger')-.04,.4],["pec_bounce",v('bigger')+.1,.45],["es_impact",v('stronger')+.05,.4],
["whoosh_short",Q.S1,.3],["es_thud",23.21,.65],["strain_grunt",v('lift')+.05,.3],["strain_grunt",v('bring')+.05,.4],["es_swish",v('slowly'),.2],["es_thud",v('down')+.2,.25],
["pop_soft",v('ten')-.04,.4],["strain_grunt",v('ten')-.05,.3],["es_thud",v('three')-.2,.25],["pop_soft",v('three')-.02,.4],["strain_grunt",v('three')-.05,.3],["es_squeak",v('and',3)+.15,.25],["es_squeak",v('rush')+.2,.2],
["swish",Q.E1,.3],["es_squeak",Q.E1+.05,.25],["pop_soft",v('lose')-.04,.3],["whistle_down",v('lose')+.1,.16],["pec_bounce",vi('fat',3)+.1,.3],
["pop_soft",Q.F1,.25],["es_swish",v('no',2),.2],["es_squeak",v('favourite')+.1,.35],["es_squeak",v('food')+.1,.25],
["es_tick",Q.G1+.20,.6],["es_tick",Q.G1+.44,.4],["es_tick",Q.G1+.60,.25],["sad_sting",v('starve')-.02,.22],["shiver",v('starve')+.02,.2],
["es_ding",Q.G2,.25],["pop_soft",Q.G2+.16,.4],["es_swish",v('little'),.3],["pop_soft",v('less'),.35],
["pop",v('enough')+.13,.4],["pop",v('protein')+.09,.4],["pop",v('protein')+.29,.4],["pop",v('protein')+.49,.4],
["birds",Q.P1,.22],["pop_soft",v('move')-.05,.35],["night",v('the',3) if False else 43.75,.18]]
c+=[["es_thud",round(Q.P1-.25*Q.STEP/2+Q.STEP*k,3),.28] for k in range(1,5)]
c+=[["es_ticktock",Q.W1+.05,.3],["swoosh_up",v('time')-.04,.25],["pop_soft",v('time'),.3],["swoosh_up",v('time')+.6,.25],["magic",v('time')+.68,.2]]
c+=[["strain_grunt",Q.T1_+.05+.62*k,.4] for k in range(4)]+[["strain_grunt",v('hard')-.05,.55],["es_teeth",v('hard')+.3,.2],["es_thud",v('them',4)+.16,.6],["boing",v('them',4)+.2,.3],["out_of_breath",v('them',4)+.3,.18],
["swish",Q.K1,.25],["stretch",v('reducing'),.35],["es_squeak",v('fat',4),.3],["pec_bounce",vi('fat',4)+.08,.35],["es_swish",Q.Zp,.4],["swish",Q.Lv,.25],["pop_soft",Q.Lv+.12,.4],["pop_soft",Q.Lv+.36,.4],["es_ding",Q.Lv+.62,.35]]
json.dump([[n,round(max(0,t),3),a] for n,t,a in sorted(c,key=lambda q:q[1])],open('cues_full.json','w'));print(len(c))
