import bpy, random, math, sys
out = sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, col, rough=.5, metal=0, emit=None, es=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = es
    return m
CON = mat('concrete', (0.80, 0.82, 0.81), .55)
GLS = mat('glass', (0.035, 0.03, 0.07), .08, .9)
LIT = mat('lit', (0.25, 0.5, 0.45), .3, 0, (0.45, 0.82, 0.74), 1.5)
MNT = mat('mint', (0.27, 0.53, 0.47), .35)
DRK = mat('dark', (0.06, 0.04, 0.09), .5)
def box(size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.scale = size; o.data.materials.append(m); return o
def tower(cx, cy, w, d, h, floor=3.0, bay=2.0, seed=1, lit=.13):
    rnd = random.Random(seed)
    box((w, d, h), (cx, cy, h/2), GLS)
    n = int(h/floor)
    for i in range(n+1):
        box((w+1.1, d+1.1, .5), (cx, cy, min(i*floor, h)), CON)
    nx = int(w/bay); ny = int(d/bay)
    for i in range(nx+1):
        x = cx - w/2 + i*w/nx
        for y in (cy-d/2-.2, cy+d/2+.2): box((.3, .9, h), (x, y, h/2), CON)
    for j in range(ny+1):
        y = cy - d/2 + j*d/ny
        for x in (cx-w/2-.2, cx+w/2+.2): box((.9, .3, h), (x, y, h/2), CON)
    for f in range(n):
        z = f*floor + floor/2
        for i in range(nx):
            if rnd.random() < lit: box((w/nx-.5, .06, floor-.8), (cx-w/2+(i+.5)*w/nx, cy-d/2-.04, z), LIT)
        for j in range(ny):
            if rnd.random() < lit: box((.06, d/ny-.5, floor-.8), (cx+w/2+.04, cy-d/2+(j+.5)*d/ny, z), LIT)
    box((w+.7, d+.7, 1.2), (cx, cy, h+.6), CON)
tower(0, 0, 12, 12, 60, seed=3)
tower(-14.5, 5, 10, 10, 39, seed=8)
tower(11, 13, 9, 9, 27, seed=5, lit=.1)
box((40, 30, 4.5), (-2, 6, 2.25), CON)
box((40.4, 30.4, 2.6), (-2, 6, 2.2), GLS)
box((41, 31, .6), (-2, 6, 4.8), CON)
box((1.1, 1.1, 61.2), (6.6, -6.6, 30.6), MNT)
box((6, 6, 3), (-1, 1, 62.5), DRK)
bpy.ops.object.camera_add(location=(62, -78, 9), rotation=(math.radians(90), 0, math.radians(38.5)))
cam = bpy.context.object; sc.camera = cam
cam.data.lens = 46; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.shift_y = 0.33; cam.data.shift_x = -0.03
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(62), 0, math.radians(-24)))
s = bpy.context.object; s.data.energy = 4.2; s.data.angle = math.radians(3)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; nt = w.node_tree
tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0])
e = cr.color_ramp.elements; e[0].position = 0.0; e[0].color = (0.03, 0.02, 0.05, 1); e[1].position = 0.55; e[1].color = (0.50, 0.74, 0.70, 1)
m2 = cr.color_ramp.elements.new(0.12); m2.color = (0.16, 0.20, 0.26, 1)
bg.inputs[1].default_value = 0.75
sc.render.engine = 'CYCLES'; sc.cycles.samples = 128; sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x = 1200; sc.render.resolution_y = 1500
try:
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception as ex:
    print('LOOKFAIL', ex)
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
