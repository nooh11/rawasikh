# Abstract glass forms in the brand colours. Run: blender -b -P glass.py -- out.png [samples]
import bpy, math, sys
args = sys.argv[sys.argv.index('--')+1:]
out = args[0]; samples = int(args[1]) if len(args) > 1 else 200
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def glass(name, col, rough=0.02, ior=1.48):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['IOR'].default_value = ior
    for k in ('Transmission Weight', 'Transmission'):
        if k in b.inputs: b.inputs[k].default_value = 1.0; break
    return m
G1 = glass('g1', (0.72, 0.93, 0.89)); G2 = glass('g2', (0.80, 0.82, 0.98)); G3 = glass('g3', (0.55, 0.85, 0.80), 0.06)

def lens(loc, rot, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = scale; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); return o
r = math.radians
lens((-1.6, 0.5, 3.1), (r(64), r(14), r(28)), (3.3, 2.5, 0.62), G1)
lens((1.3, 0, -2.3), (r(108), r(-22), r(-24)), (3.6, 2.7, 0.7), G2)
lens((-3.6, 2.5, -0.6), (r(80), r(40), r(60)), (2.4, 2.4, 0.9), G3)

bpy.ops.object.camera_add(location=(0.2, -11, 0.3), rotation=(r(90), 0, 0)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 58
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree
bg = nt.nodes['Background']; outn = nt.nodes['World Output']
tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0])
def ramp(stops):
    c = nt.nodes.new('ShaderNodeValToRGB'); c.color_ramp.interpolation = 'B_SPLINE'
    e = c.color_ramp.elements
    e[0].position, e[0].color = stops[0][0], (*stops[0][1], 1); e[1].position, e[1].color = stops[-1][0], (*stops[-1][1], 1)
    for pos, col in stops[1:-1]:
        n = e.new(pos); n.color = (*col, 1)
    return c
INK = (0.020, 0.011, 0.034)
rz = ramp([(0.0, INK), (0.30, (0.05, 0.09, 0.11)), (0.52, (0.42, 0.72, 0.68)), (0.66, (0.04, 0.03, 0.07)), (0.82, (0.38, 0.36, 0.85)), (1.0, (0.9, 1.0, 0.98))])
rx = ramp([(0.0, (0.25, 0.25, 0.3)), (0.5, (1, 1, 1)), (1.0, (0.35, 0.3, 0.45))])
nt.links.new(sp.outputs['Z'], rz.inputs[0]); nt.links.new(sp.outputs['X'], rx.inputs[0])
mul = nt.nodes.new('ShaderNodeMixRGB'); mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = 1.0
nt.links.new(rz.outputs[0], mul.inputs[1]); nt.links.new(rx.outputs[0], mul.inputs[2])
lp = nt.nodes.new('ShaderNodeLightPath'); pick = nt.nodes.new('ShaderNodeMixRGB'); pick.inputs[2].default_value = (*INK, 1)
nt.links.new(lp.outputs['Is Camera Ray'], pick.inputs[0]); nt.links.new(mul.outputs[0], pick.inputs[1])
nt.links.new(pick.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.6

sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 16; sc.cycles.transmission_bounces = 16; sc.cycles.glossy_bounces = 8; sc.cycles.caustics_refractive = True
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as ex: print('GPUFAIL', ex)
sc.render.film_transparent = False
sc.render.resolution_x = 1100; sc.render.resolution_y = 1400
try:
    sc.view_settings.view_transform = 'Standard'
except Exception as ex: print('LOOKFAIL', ex)
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
