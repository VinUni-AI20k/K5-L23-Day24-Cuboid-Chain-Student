"""Day 24: R_DUP flags possible duplicate cuboids using oriented BEV IoU > 0.3.
Read-only CLI and rule_dup(box, ctx) for integration into checks.py.
A flag is not proof of E6. Review both boxes against LiDAR/camera.
"""
import argparse
import csv
import math
from collections import defaultdict
from itertools import combinations
from pathlib import Path

THRESHOLD = 0.3
EPS = 1e-10


def corners(b):
    c, s = math.cos(b['yaw']), math.sin(b['yaw'])
    l, w = b['l']/2, b['w']/2
    return [(b['x']+c*u-s*v, b['y']+s*u+c*v)
            for u,v in [(-l,-w),(l,-w),(l,w),(-l,w)]]


def cross(a,b,p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])


def intersection(subject, clip):
    for a,b in zip(clip, clip[1:]+clip[:1]):
        if not subject:
            break
        out=[]
        p=subject[-1]
        for q in subject:
            dp,dq=cross(a,b,p),cross(a,b,q)
            pin,qin=dp>=-EPS,dq>=-EPS
            if pin != qin and abs(dp-dq)>EPS:
                t=max(0.,min(1.,dp/(dp-dq)))
                out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
            if qin:
                out.append(q)
            p=q
        subject=out
    return subject


def area(poly):
    if len(poly)<3:
        return 0.
    x,y=poly[0]
    p=[(a-x,b-y) for a,b in poly]
    return abs(sum(a*d-b*c for (a,b),(c,d) in zip(p,p[1:]+p[:1])))/2


def bev_iou(a,b):
    if math.hypot(a['x']-b['x'],a['y']-b['y']) > (math.hypot(a['l'],a['w'])+math.hypot(b['l'],b['w']))/2:
        return 0.
    aa,bb=a['l']*a['w'],b['l']*b['w']
    i=min(aa,bb,area(intersection(corners(a),corners(b))))
    return i/(aa+bb-i)


def rule_dup(box, ctx):
    # Integration interface of checks_starter.py. Flag both candidates, including
    # cross-class overlaps; reviewer decides which, if either, is a ghost.
    return ['E6'] if any(other['id']!=box['id'] and bev_iou(box,other)>THRESHOLD
                         for other in ctx.boxes) else []


def scan(path, limit, threshold):
    groups=defaultdict(list)
    seen=set()
    with path.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not {'frame','id','class','x','y','l','w','yaw'} <= set(reader.fieldnames or []):
            raise ValueError(f'{path}: missing required columns')
        for row in reader:
            key=(row['frame'],row['id'])
            b={k:float(row[k]) for k in ('x','y','l','w','yaw')}
            if not all(map(math.isfinite,b.values())) or min(b['l'],b['w'])<=0 or key in seen or not key[1]:
                raise ValueError(f'{path}:{reader.line_num}: invalid or duplicate ID')
            seen.add(key)
            if math.hypot(b['x'],b['y'])<=limit:
                groups[key[0]].append(dict(b,id=key[1],cls=row['class']))
    flags=[]
    for frame,boxes in groups.items():
        for a,b in combinations(boxes,2):
            i=bev_iou(a,b)
            if i>threshold:
                flags.append([path.name,frame,a['id'],a['cls'],b['id'],b['cls'],f'{i:.6f}','E6','R_DUP'])
    return len(seen),sum(map(len,groups.values())),flags


def selftest():
    a=dict(x=0,y=0,l=4,w=2,yaw=0)
    assert abs(bev_iou(a,a)-1)<1e-9
    assert bev_iou(a,dict(a,x=10))==0
    assert abs(bev_iou(a,dict(a,x=2))-1/3)<1e-9
    assert abs(bev_iou(a,dict(a,yaw=math.pi/2))-1/3)<1e-9
    assert abs(bev_iou(a,dict(a,yaw=math.pi))-1)<1e-9
    assert bev_iou(a,dict(a,x=4))==0
    print('Self-test: 6/6 passed (synthetic geometry only)')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshots',nargs='*',type=Path)
    p.add_argument('--limit',type=float,choices=(30.,50.),default=50.)
    p.add_argument('--threshold',type=float,default=THRESHOLD)
    p.add_argument('--out',type=Path)
    p.add_argument('--self-test',action='store_true')
    a=p.parse_args()
    if a.self_test:
        selftest()
    if not a.snapshots:
        if a.self_test: return
        p.error('snapshot required')
    if not a.out or not 0<a.threshold<1:
        p.error('--out and 0 < threshold < 1 required')
    if a.out.resolve() in {x.resolve() for x in a.snapshots}:
        p.error('output must not overwrite snapshots')
    flags=[]
    try:
        for path in a.snapshots:
            total,inside,rows=scan(path,a.limit,a.threshold)
            print(f'{path.name}: total={total}, in_range={inside}, R_DUP_pairs={len(rows)}')
            flags.extend(rows)
        a.out.parent.mkdir(parents=True,exist_ok=True)
        with a.out.open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f)
            w.writerow(['snapshot','frame','box_id_a','class_a','box_id_b','class_b','bev_iou','ma_loi_du_kien','luat'])
            w.writerows(flags)
    except (OSError,ValueError) as e:
        p.exit(2,f'{e}\n')
    print(f'Total candidate pairs: {len(flags)}. Output: {a.out}')

if __name__=='__main__':
    main()
