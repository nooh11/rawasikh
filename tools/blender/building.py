# Curved-balcony tower with glass walls and lit interiors. Run: blender -b -P tower.py -- out.png [samples]
import bpy, bmesh, math, random, sys
args = sys.argv[sys.argv.index('--')+1:]
out = args[0]; samples = int(args[1]) if len(args) > 1 else 160
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
rnd = random.Random(7)

def principled(name, col, rough=.5, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m
def emission(name, col, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = strength
    nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0]); return m
def glass(name, tint, gloss):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    t = nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (*tint, 1)
    g = nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = 0.03
    f = nt.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value = 1.5
    ma = nt.nodes.new('ShaderNodeMath'); ma.operation = 'ADD'; ma.use_clamp = True; ma.inputs[1].default_value = gloss
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(f.outputs[0], ma.inputs[0]); nt.links.new(ma.outputs[0], mix.inputs[0])
    nt.links.new(t.outputs[0], mix.inputs[1]); nt.links.new(g.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], nt.nodes['Material Output'].inputs[0]); return m

WHITE = principled('plaster', (0.86, 0.85, 0.82), .42)
STONE = principled('stone', (0.42, 0.40, 0.38), .6)
CORE = principled('core', (0.30, 0.29, 0.28), .7)
FLOOR = principled('floor', (0.55, 0.50, 0.44), .5)
FRAME = principled('frame', (0.05, 0.05, 0.06), .35, .8)
GLASS = glass('glass', (0.30, 0.50, 0.50), 0.22)
RAIL = glass('rail', (0.90, 0.96, 0.95), 0.04)
LIGHTS = [emission('l%d' % i, c, s) for i, (c, s) in enumerate([((1.0, 0.78, 0.50), 9.0), ((1.0, 0.84, 0.62), 4.0), ((0.70, 0.92, 0.90), 2.5), ((1.0, 0.8, 0.6), 0.6)])]

N = 144
def outline(scale, f=None, a=13.5, b=10.5, n=3.0):
    pts = []
    for i in range(N):
        t = 2*math.pi*i/N; c, s = math.cos(t), math.sin(t)
        x = a*math.copysign(abs(c)**(2/n), c); y = b*math.copysign(abs(s)**(2/n), s)
        k = scale
        if f is not None:
            k *= 1 + 0.075*math.sin(2*t + 1.6*math.sin(f*0.45)) + 0.045*math.sin(3*t - f*0.7 + 1.0)
        pts.append((x*k, y*k))
    return pts
def prism(pts, z0, z1, m, caps=True, bevel=0.0, smooth=False):
    bm = bmesh.new()
    lo = [bm.verts.new((x, y, z0)) for x, y in pts]; hi = [bm.verts.new((x, y, z1)) for x, y in pts]
    n = len(pts)
    for i in range(n):
        f = bm.faces.new((lo[i], lo[(i+1) % n], hi[(i+1) % n], hi[i])); f.smooth = smooth
    if caps:
        bm.faces.new(reversed(lo)); bm.faces.new(hi)
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); me.materials.append(m)
    if bevel:
        mod = o.modifiers.new('b', 'BEVEL'); mod.width = bevel; mod.segments = 4; mod.limit_method = 'ANGLE'; mod.angle_limit = math.radians(50)
    return o
def box(size, loc, m, rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=(0, 0, rot)); o = bpy.context.object; o.scale = size; o.data.materials.append(m); return o

FH = 3.5; NF = 22; Z0 = 9.0
# podium: two wide levels in the same curved language
for i, (sc_, h) in enumerate([(1.55, 4.5), (1.42, 4.5)]):
    z = i*4.5
    prism(outline(sc_*0.93), z, z+h-0.5, GLASS, caps=False, smooth=True)
    prism(outline(sc_*0.90), z+h-0.75, z+h-0.6, LIGHTS[1])
    prism(outline(sc_*0.5), z, z+h-0.5, STONE, smooth=True)
    prism(outline(sc_, f=i*3+1), z+h-0.5, z+h, WHITE, bevel=0.12, smooth=True)
    g = outline(sc_*0.93)
    for j in range(0, N, 4): box((.14, .14, h-0.5), (g[j][0], g[j][1], z+(h-0.5)/2), FRAME)
# tower floors
core = outline(0.36)
prism(core, Z0, Z0+NF*FH, CORE, smooth=True)
gl = outline(0.86)
for f in range(NF):
    z = Z0 + f*FH
    prism(gl, z, z+FH-0.45, GLASS, caps=False, smooth=True)
    prism(outline(0.84), z+0.02, z+0.06, FLOOR)
    prism(outline(0.82), z+FH-0.62, z+FH-0.55, rnd.choices(LIGHTS, weights=[3, 4, 2, 3])[0])
    slab = outline(1.0, f=f)
    prism(slab, z+FH-0.45, z+FH, WHITE, bevel=0.1, smooth=True)
    prism([(x*0.985, y*0.985) for x, y in slab], z+FH, z+FH+1.05, RAIL, caps=False, smooth=True)
    for j in range(0, N, 6): box((.1, .1, FH-0.45), (gl[j][0], gl[j][1], z+(FH-0.45)/2), FRAME)
    # a few interior partitions so floors do not read as empty
    for _ in range(3):
        a = rnd.uniform(0, 2*math.pi); r = rnd.uniform(4, 8)
        box((rnd.uniform(3, 6), .25, FH-0.6), (r*math.cos(a), r*math.sin(a)*0.75, z+(FH-0.6)/2), WHITE, rot=rnd.choice([0, math.pi/2]))
top = Z0 + NF*FH
prism(outline(1.12, f=NF+2), top, top+0.7, WHITE, bevel=0.2, smooth=True)
prism(outline(0.5), top+0.7, top+3.2, STONE, smooth=True)
prism(outline(0.62, f=3), top+3.2, top+3.7, WHITE, bevel=0.15, smooth=True)

# camera: low, looking up
tgt = bpy.data.objects.new('t', None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 30)
bpy.ops.object.camera_add(location=(66, -96, 22)); cam = bpy.context.object; sc.camera = cam
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
cam.data.lens = 36; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.shift_y = 0.19

w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
try:
    sky = nt.nodes.new('ShaderNodeTexSky')
    for k, v in (('sun_elevation', math.radians(16)), ('sun_rotation', math.radians(230)), ('sun_intensity', 0.6), ('air_density', 1.6), ('dust_density', 2.0)):
        try: setattr(sky, k, v)
        except Exception as ex: print('SKYATTR', k, ex)
    nt.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.10
except Exception as ex:
    print('SKYFAIL', ex); bg.inputs[0].default_value = (0.35, 0.5, 0.6, 1); bg.inputs[1].default_value = 0.6
bpy.ops.object.light_add(type='AREA', location=(-30, -70, 50)); a = bpy.context.object; a.data.energy = 60000; a.data.size = 60; a.data.color = (0.62, 0.85, 0.82)
ca = a.constraints.new('TRACK_TO'); ca.target = tgt; ca.track_axis = 'TRACK_NEGATIVE_Z'; ca.up_axis = 'UP_Y'

sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.cycles.transparent_max_bounces = 24; sc.cycles.max_bounces = 8
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as ex: print('GPUFAIL', ex)
sc.render.film_transparent = True
sc.render.resolution_x = 1200; sc.render.resolution_y = 1600
try:
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception as ex: print('LOOKFAIL', ex)
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
