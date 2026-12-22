from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
import mujoco
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'data/camera_dataset.npz');p.add_argument('--width',type=int,default=320);p.add_argument('--height',type=int,default=240);a=p.parse_args()
m=mujoco.MjModel.from_xml_path(str(ROOT/'assets/seven_camera.xml'));d=mujoco.MjData(m)
names=['top_camera','wrist_camera'];ids=[mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_CAMERA,x) for x in names]
if any(x<0 for x in ids):raise RuntimeError('missing cameras '+str(names))
traj=json.loads((ROOT/'data/trajectory.json').read_text())['trajectory']
try:r=mujoco.Renderer(m,height=a.height,width=a.width)
except Exception as e:raise RuntimeError('MuJoCo Renderer needs a working OpenGL context') from e
top=[];wrist=[];depth=[];times=[];state=[];tcp=[]
for row in traj:
 d.qpos[:7]=np.asarray(row['q']);mujoco.mj_forward(m,d)
 r.disable_depth_rendering();r.update_scene(d,camera=names[0]);top.append(r.render().copy());r.update_scene(d,camera=names[1]);wrist.append(r.render().copy())
 r.enable_depth_rendering();r.update_scene(d,camera=names[1]);depth.append(r.render().copy().astype('float32'));times.append(row['t']);state.append(row['q']);tcp.append(row['p'])
a.output.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(a.output,rgb_top=np.asarray(top,dtype='uint8'),rgb_wrist=np.asarray(wrist,dtype='uint8'),depth_wrist=np.asarray(depth,dtype='float32'),time=np.asarray(times),state=np.asarray(state),tcp=np.asarray(tcp))
meta={'format':'LeRobot-style synchronized sample bundle','cameras':names,'rgb_top':'T,H,W,3 uint8','rgb_wrist':'T,H,W,3 uint8','depth_wrist':'T,H,W float32','state':'T,7','tcp':'T,3','time':'T seconds'}
a.output.with_suffix('.json').write_text(json.dumps(meta,indent=2));Image.fromarray(np.asarray(top[len(top)//2])).save(a.output.with_name('top_camera_preview.png'));print('saved',len(times),'samples to',a.output)
