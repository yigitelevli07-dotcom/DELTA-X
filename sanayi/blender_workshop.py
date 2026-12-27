import bpy, math, os
from mathutils import Vector
# SANAYI SIMULATOR - Blender workshop asset generator
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for m in list(bpy.data.materials): bpy.data.materials.remove(m)
def material(name, color, metallic=0.0, roughness=0.65):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value=(*color,1); bs.inputs['Metallic'].default_value=metallic; bs.inputs['Roughness'].default_value=roughness
    return m
concrete=material('Concrete | warm industrial',(.32,.34,.34),0,.92)
wall=material('Paint | workshop grey',(.43,.47,.47),0,.82)
orange=material('Safety orange',(.95,.31,.055),.12,.48)
steel=material('Brushed steel',(.22,.27,.29),.78,.34)
dark=material('Rubber and dark trim',(.035,.045,.05),.05,.92)
blue=material('Tool cabinet blue',(.055,.19,.28),.28,.48)
yellow=material('Safety yellow',(.98,.63,.08),.12,.52)
glass=material('Smoky glass',(.10,.20,.22),.35,.22)
lightmat=material('LED diffuser',(1,.78,.43),.05,.25)
def bevel(obj, amount=.06, segments=2):
    mod=obj.modifiers.new('Soft manufactured edges','BEVEL'); mod.width=amount; mod.segments=segments
    obj.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
    return obj
def cube(name, loc, scale, mat, edge=.035):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:o.data.materials.append(mat)
    if edge:bevel(o,min(edge,min(scale)*.22))
    return o
def cyl(name, loc, radius, depth, mat, vertices=24, rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc, rotation=rotation); o=bpy.context.object; o.name=name
    if mat:o.data.materials.append(mat)
    bevel(o,.025,2); return o
def torus(name, loc, major, minor, mat, rotation=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, major_segments=32, minor_segments=10, location=loc, rotation=rotation); o=bpy.context.object; o.name=name
    if mat:o.data.materials.append(mat)
    return o
# Main shell: open front for customer vehicles, solid side and rear walls.
cube('Left insulated wall',(-11.05,4,0),(.4,8,17.5),wall)
cube('Right insulated wall',(11.05,4,0),(.4,8,17.5),wall)
cube('Rear wall',(0,4,8.55),(22.5,8,.4),wall)
cube('Rear upper fascia',(0,7.65,8.25),(22.5,.7,.5),steel)
# Structural roof trusses and partial canopy: keeps the service bay bright and readable.
for x in [-10.4,-5.2,0,5.2,10.4]:
    cube('Roof cross beam',(x,7.65,0),(.22,.32,17),steel,.045)
for z in [-8.2,0,8.2]:
    cube('Roof longitudinal beam',(0,7.85,z),(22,.28,.22),steel,.045)
for x in [-10.8,10.8]:
    cube('Front corner safety column',(x,3.9,-8.15),(.38,7.8,.38),orange,.05)
# Rear windows and workshop identity panels.
for x in [-7.2,-2.4,2.4,7.2]:
    cube('Rear window frame',(x,5.1,8.31),(2.05,1.65,.16),steel,.04)
    cube('Rear tinted window',(x,5.1,8.20),(1.82,1.42,.05),glass,.02)
# Two-post hydraulic lift, with feet, columns, pads and articulated arms.
for x in [-6.4,6.4]:
    cube('Hydraulic lift column',(x,3.05,-1.1),(.48,6.1,.5),blue,.09)
    cube('Lift top cap',(x,6.18,-1.1),(.68,.2,.68),orange,.04)
    cube('Lift base plate',(x,.13,-1.1),(1.35,.22,1.0),steel,.04)
    for side in [-1,1]:
        cube('Lift swing arm',(x+side*.78,.38,-1.1),(1.7,.18,.22),orange,.045)
        cyl('Rubber lift pad',(x+side*1.48,.52,-1.1),.16,.12,dark,20)
# Tool cabinets, drawer pulls, worktops and wall-mounted pegboards.
for x in [-9.2,9.2]:
    cube('Mechanic tool cabinet',(x,1.25,3.4),(1.35,2.5,1.0),blue,.09)
    cube('Cabinet top',(x,2.55,3.4),(1.48,.14,1.08),steel,.04)
    for y in [.62,1.12,1.62,2.12]:
        cube('Drawer front',(x,y,2.88),(1.16,.38,.055),steel,.025)
        cube('Drawer pull',(x,y,2.83),(.34,.055,.07),dark,.018)
    cube('Tool pegboard',(x,3.9,7.95),(2.4,1.35,.18),blue,.04)
    for ix in range(5):
        for iy in range(3):
            cyl('Pegboard hook marker',(x-.8+ix*.4,3.55+iy*.3,7.82),.045,.12,yellow,12,(math.pi/2,0,0))
# Heavy workbench with vice and small tool shapes.
cube('Mechanic workbench',(-7.8,.72,-5.9),(4.2,1.05,1.25),steel,.07)
cube('Workbench timber top',(-7.8,1.32,-5.9),(4.3,.16,1.32),dark,.035)
for x in [-9.3,-6.3]:
    cube('Workbench leg',(x,.38,-5.9),(.16,.76,1.0),dark,.025)
cube('Bench vice',(-8.7,1.52,-5.9),(.58,.28,.4),blue,.04)
for i in range(6):
    cube('Hand tool',( -9.1+i*.48,1.52,-5.35),(.12,.08,.58),orange if i%2==0 else steel,.025)
# Spare-parts shelves on rear wall, stocked with boxes and oil containers.
for z in [5.9,3.8,1.7]:
    cube('Parts shelf',(0,2.35,z),(8.6,.16,.85),steel,.04)
    for x in [-3.5,-2.2,-.9,.9,2.2,3.5]:
        cube('Parts carton',(x,2.82,z),(0.82,.82,.65),yellow if x<0 else blue,.045)
# Tyre rack and stacked tyres.
for x in [7.4,9.3]:
    for y in [1.0,2.1,3.2]:
        torus('Stacked spare tyre',(x,y,-5.7),.43,.15,dark)
# Engine stand and detailed engine block.
cube('Engine stand base',(7.7,.22,-2.7),(1.7,.24,1.2),dark,.05)
cube('Engine block',(7.7,1.25,-2.7),(1.15,1.3,.92),steel,.08)
for x in [7.35,7.7,8.05]:
    cyl('Engine cylinder head',(x,1.98,-2.7),.16,.22,dark,16)
# Overhead industrial LED strips.
for x in [-7,0,7]:
    cube('LED ceiling fixture',(x,7.35,-1.0),(3.2,.12,.38),lightmat,.06)
# Safety markings along the lift and floor-edge bumpers.
for x in [-10.35,10.35]:
    for z in [-5,-3,-1,1,3,5]:
        cube('Wall safety marker',(x,1.1,z),(.08,.28,.48),yellow,.015)
# Keep all geometry in one clean export collection.
coll=bpy.data.collections.new('SANAYI SIMULATOR | Workshop'); bpy.context.scene.collection.children.link(coll)
for obj in list(bpy.context.scene.objects):
    for c in list(obj.users_collection): c.objects.unlink(obj)
    coll.objects.link(obj)
bpy.ops.object.select_all(action='SELECT')
bpy.context.view_layer.objects.active=bpy.context.selected_objects[0]
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','models','workshop.glb')
os.makedirs(os.path.dirname(out),exist_ok=True)
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',use_selection=True,export_apply=True)
if not os.path.isfile(out) or os.path.getsize(out) < 10000:
    raise RuntimeError('Blender workshop GLB export failed or produced an empty file')
print('Exported Blender workshop:',out,os.path.getsize(out),'bytes')
