#!/usr/bin/env python3
"""Inspect static manuscript contact at native resolution, without redrawing ink.

No resampling, dilation, closing, smoothing, or inferred letter recognition is
used. Results concern image pixels only, not pen motion or joining permission.
"""
from pathlib import Path
from collections import deque
import argparse, hashlib, json
import numpy as np
from PIL import Image
from scipy.ndimage import label


def select_seed(gray, x, y, radius):
    x0=max(0,x-radius);y0=max(0,y-radius)
    region=gray[y0:y+radius+1,x0:x+radius+1]
    yy,xx=np.indices(region.shape)
    candidates=sorted(zip(region.ravel().tolist(),
        ((xx+x0-x)**2+(yy+y0-y)**2).ravel().tolist(),
        (yy+y0).ravel().tolist(),(xx+x0).ravel().tolist()))
    value,_,sy,sx=candidates[0]
    return (sx,sy),value


def state(gray, points, threshold, connectivity):
    structure=np.ones((3,3),dtype=np.uint8) if connectivity==8 else np.array([[0,1,0],[1,1,1],[0,1,0]],dtype=np.uint8)
    labels,count=label(gray<threshold,structure=structure)
    ids=[int(labels[y,x]) for x,y in points]
    same=bool(ids[0] and ids[0]==ids[1])
    result={'threshold_strictly_below':threshold,'connectivity':connectivity,
            'seed_component_ids':ids,'both_seeds_dark':all(ids),
            'same_component':same,'component_count':int(count)}
    if same:
        ys,xs=np.nonzero(labels==ids[0])
        result.update(component_pixels=len(xs),
            component_bbox_local=[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)],
            component_reaches_roi_edge=bool(np.any(xs==0)|np.any(ys==0)|np.any(xs==gray.shape[1]-1)|np.any(ys==gray.shape[0]-1)))
    return result


def path_at(gray, points, threshold, connectivity):
    starts,goal=points
    offsets=[(-1,0),(1,0),(0,-1),(0,1)]
    if connectivity==8:offsets += [(-1,-1),(-1,1),(1,-1),(1,1)]
    queue=deque([starts]);previous={starts:None}
    while queue:
        x,y=queue.popleft()
        if (x,y)==goal:break
        for dx,dy in offsets:
            q=(x+dx,y+dy)
            if 0<=q[0]<gray.shape[1] and 0<=q[1]<gray.shape[0] and q not in previous and gray[q[1],q[0]]<threshold:
                previous[q]=(x,y);queue.append(q)
    if goal not in previous:return []
    out=[];p=goal
    while p is not None:out.append(p);p=previous[p]
    return out[::-1]


def inspect(image_path, manifest):
    digest=hashlib.sha256(image_path.read_bytes()).hexdigest()
    expected=manifest.get('source_sha256')
    if expected and digest!=expected:raise ValueError('Source hash differs from the recorded native raster')
    native=Image.open(image_path).convert('L')
    if list(native.size)!=manifest['source_dimensions']:raise ValueError('Native source dimensions differ')
    x0,y0,x1,y1=manifest['roi'];gray=np.array(native)[y0:y1,x0:x1]
    seeds=[];seed_values=[]
    for sx,sy in manifest['body_seeds']:
        p,value=select_seed(gray,sx-x0,sy-y0,manifest.get('seed_radius',1))
        seeds.append(p);seed_values.append(value)
    rows=[state(gray,seeds,t,c) for t in manifest['thresholds'] for c in (4,8)]
    transitions=[]
    for c in (4,8):
        first=next((t for t in range(max(seed_values)+1,256) if state(gray,seeds,t,c)['same_component']),None)
        row={'connectivity':c,'first_connected_threshold':first}
        if first is not None:
            path=path_at(gray,seeds,first,c)
            values=[int(gray[y,x]) for x,y in path]
            weakest=[(x+x0,y+y0) for (x,y),v in zip(path,values) if v==max(values)]
            row.update(first_path_native_coordinates=[[x+x0,y+y0] for x,y in path],
                weakest_path_gray=max(values),weakest_path_pixel_centres=weakest,
                first_path_steps=len(path)-1)
        transitions.append(row)
    return {'method_version':1,'source_file':image_path.name,'source_sha256':digest,
        'source_dimensions':list(native.size),'source_url':manifest.get('source_url'),
        'roi_native_pixels':manifest['roi'],
        'seed_method':'Fixed darkest pixel within each supplied native seed neighborhood; ties choose nearest seed centre.',
        'requested_seeds':manifest['body_seeds'],'selected_native_seed_pixels':[[x+x0,y+y0] for x,y in seeds],
        'seed_grayscale_values':seed_values,'measurements':rows,'transitions':transitions,
        'text':manifest.get('text'),'letter_identity_verified':manifest.get('letter_identity_verified',False),
        'processing':'Native Pillow L conversion; strict grayscale threshold; connected components and pixel path only. No pixel modification, enlargement or morphological operation.',
        'limits':['Static contact does not establish stroke order, pen lifts or a reusable letter-pair permission.',
                  'JPEG artifacts, scanning, ruled paper and touching strokes can affect connectivity.',
                  'The ROI and seeds are human annotations. Geometry does not validate their transcription.',
                  'A component reaching the ROI boundary can be clipped or connected to excluded content; inspect the full word.',
                  'A first connected threshold is a sensitivity measurement, not a truth score.']}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--image',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();result=inspect(a.image,json.loads(a.manifest.read_text()))
    a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'output':str(a.output),'source_sha256':result['source_sha256'],'transitions':[{k:v for k,v in x.items() if k!='first_path_native_coordinates'} for x in result['transitions']]},ensure_ascii=False))
