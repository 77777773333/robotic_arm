from pathlib import Path
import mujoco
root=Path(__file__).resolve().parents[1];m=mujoco.MjModel.from_xml_path(str(root/'assets/seven_camera.xml'));names=[mujoco.mj_id2name(m,mujoco.mjtObj.mjOBJ_CAMERA,i) for i in range(m.ncam)];print({'nq':m.nq,'nu':m.nu,'cameras':names,'joints':m.njnt});assert m.nq==7 and m.nu==7 and set(names)=={'top_camera','wrist_camera'};print('MuJoCo model validation passed')
