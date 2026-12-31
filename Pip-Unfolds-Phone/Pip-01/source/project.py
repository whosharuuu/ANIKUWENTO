import bpy as B, json
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view as proj
from mathutils import Vector
S=B.context.scene
root=Path(__file__).resolve().parent
B.context.preferences.filepaths.save_version=0
ed=S.sequence_editor;ed.strips.remove(ed.strips[0])
ed.strips.new_sound('English dialogue • Mara & narrator',str(root/'dialogue.wav'),1,1)
B.ops.file.pack_all()
B.ops.wm.save_as_mainfile(filepath=str(root.parent/'Pip-Unfolds-01.blend'),compress=True)
res={}
for i in range(1,1047,2):
 S.frame_set(i)
 def xy(x,z):
  u,v,_=proj(S,S.camera,Vector((x,-1.16,z)))
  return [round(u*1080,2),round((1-v)*1920,2)]
 res[i]=[xy(1.538,.46),xy(1.538,.721),xy(1.799,.46)]
(root/'projected.json').write_text(json.dumps(res))
