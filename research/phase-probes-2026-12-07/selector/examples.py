"""Historical phase catalogues + explicit SYNTHETIC calibrated menus."""
from selector import *
import zipfile,json
from pathlib import Path
BASE=Path(__file__).resolve().parent
SRC=BASE/'originales'/'Homometria_fases_invisibles_y_sondas_puente.zip'
with zipfile.ZipFile(SRC) as z:
    data=json.loads(z.read('reparaciones.json'))
    ternary=json.loads(z.read('testigos_impares.json'))
OLD=tuple(data['frequency'])

def phase_of(left,right,old,units,m,T):
    assert sum(left)==sum(right) and len(left)==len(right)
    delta=sum(units[old.index(f)] for f in left if f in old)-sum(units[old.index(f)] for f in right if f in old)
    return tuple((j*delta*T//m)%T for j in range(m))

def binary(d16,d33):
    # All radii are prescribed angular calibration bounds (degrees), not
    # inferred from amplitude measurements. Drift is between two time slots.
    T=360
    u=tuple(int(f==25) for f in OLD)
    def ph(l,r):return phase_of(l,r,OLD,u,2,T)
    return Model(T,('ref','16@1','16@2','33@1','33@2'),('H0','H1'),(
        Probe('directa R',0,0,ph([8,8,25],[0,0,41]),(Level(5,100),Level(11,30))),
        Probe('8+8=0+16',1,0,ph([8,8],[0,16]),(Level(3,42),Level(6,25)),('16',)),
        Probe('16+25=0+41',0,2,ph([16,25],[0,41]),(Level(3,42),Level(6,25)),('16',)),
        Probe('8+25=0+33',3,0,ph([8,25],[0,33]),(Level(4,35),Level(8,22)),('33',)),
        Probe('33+8=0+41',0,4,ph([33,8],[0,41]),(Level(4,35),Level(8,22)),('33',)),
    ),((1,2,d16),(3,4,d33)),(('16',1),('33',1))).validate()

def ternary_case(j):
    old=tuple(ternary[j]['offsets'])
    units=ternary[j]['phase_units_mod_p']
    l,r,_=ternary[j]['triple_relation']
    a=l[0]+l[1]-r[0] # reference 0 in both supplied examples
    assert a not in old and r[0]==r[1]==0
    def ph(x,y):return phase_of(x,y,old,units,3,360)
    return Model(360,('ref',str(a)),('H0','H1','H2'),(
        Probe('directa',0,0,ph(l,r),(Level(6,65),Level(13,40))),
        Probe(f'{l[0]}+{l[1]}=0+{a}',1,0,ph(l[:2],[0,a]),(Level(4,30),Level(7,18))),
        Probe(f'{a}+{l[2]}=0+{r[2]}',0,1,ph([a,l[2]],[0,r[2]]),(Level(4,30),Level(7,18))),
    )).validate()

def shared():
    # Actual equal-frequency relations in synthetic old channels
    # (0,1,3,4,5,6), auxiliary 2; only the declared menu is considered.
    # H=(b1,b2); choose phi5=-b1*pi, phi6=-b2*pi and other old phases=0.
    # All three readings contain +theta. First reading is reused.
    return Model(24,('ref','2'),('00','01','10','11'),(
        Probe('2+0=1+1',0,1,(0,0,0,0),(Level(1,1),)),
        Probe('2+3=0+5',0,1,(0,0,12,12),(Level(1,1),)),
        Probe('2+4=0+6',0,1,(0,12,0,12),(Level(1,1),)),
        Probe('3+1+1=5+0+0',0,0,(0,0,12,12),(Level(2,1),)),
        Probe('4+1+1=6+0+0',0,0,(0,12,0,12),(Level(2,1),)),
    )).validate()

def cycle():
    # Three relations on a synthetic set: old (0,1,3,4,6), aux (2,5).
    # 2+0=1+1; 5+0=2+3; 4+6=5+5 has -2 coeff (not incidence)
    # Instead use 5+1=3+3, oriented backwards, to close the cycle.
    # 2+0=1+1, 5+0=2+3, 3+3=5+1 -> 0+0+3=1+1+1.
    # Old phi3=pi for H1, but p2,p3 old phases -phi3 and 2phi3.
    return Model(24,('ref','2','5'),('H0','H1'),(
        Probe('2+0=1+1',0,1,(0,0),(Level(1,1),)),
        Probe('5+0=2+3',1,2,(0,12),(Level(1,1),)),
        Probe('3+3=5+1',2,0,(0,0),(Level(1,1),)),
        Probe('0+0+3=1+1+1',0,0,(0,12),(Level(4,1),)),
    )).validate()

def adaptive_example():
    return Model(24,('ref',),('00','01','10','11'),(
        Probe('A',0,0,(0,0,12,12),(Level(1,1),)),
        Probe('B',0,0,(0,12,0,0),(Level(1,1),)),
        Probe('C',0,0,(0,0,0,12),(Level(1,1),)),
    )).validate()

def boundary():
    # Binary exact touching case: 40+40+10=90 degrees.
    return Model(360,('ref','a@1','a@2'),('H0','H1'),(
        Probe('first',1,0,(0,0),(Level(1,40),)),
        Probe('second',0,2,(0,180),(Level(1,40),)),
    ),((1,2,10),)).validate()

def bank():
    return {'binary_stable16':binary(0,0),'binary_drift16':binary(10,0),
            'binary_direct':binary(45,30),'ternary_1':ternary_case(0),
            'ternary_2':ternary_case(1),'shared_reading':shared(),
            'three_edge_cycle':cycle(),'adaptive_four':adaptive_example(),
            'boundary_touch':boundary()}
