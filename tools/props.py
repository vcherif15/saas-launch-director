import bpy,sys,math
out,names=sys.argv[sys.argv.index('--')+1],sys.argv[sys.argv.index('--')+2:]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=40; s.cycles.use_denoising=True
    s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=720
    s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    c=bpy.data.cameras.new('c'); c.lens=85; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=(0,-9,2.2); o.rotation_euler=(math.radians(76.5),0,0); s.camera=o
    l=bpy.data.lights.new('k','AREA'); l.energy=650; l.size=4; k=bpy.data.objects.new('k',l); s.collection.objects.link(k); k.location=(-4,-4,6); k.rotation_euler=(math.radians(45),0,math.radians(-45))
def mat(col,rough,tex=None,trans=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    if tex=='knit':
        L=m.node_tree.links; w=n.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=9; w.inputs['Distortion'].default_value=1.5; w.inputs['Detail'].default_value=2; w.bands_direction='Z'
        w2=n.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=12; w2.bands_direction='DIAGONAL'; mx=n.new('ShaderNodeMath'); mx.operation='MULTIPLY'; L.new(w.outputs[1],mx.inputs[0]); L.new(w2.outputs[1],mx.inputs[1])
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.09; L.new(mx.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=(*[x*.55 for x in col],1); rp.color_ramp.elements[1].color=(*col,1); L.new(mx.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],b.inputs['Base Color'])
    return m
def box(sz,bev,m,loc=(0,0,0),rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(scale=True)
    d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=8; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
for nm in names:
    reset()
    if nm.startswith('knit'):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=1.15); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.rotation_euler=(.4,.3,0)
        o.data.materials.append(mat({'knit-ochre':(.72,.36,.06),'knit-grey':(.42,.41,.40)}[nm],.95,'knit'))
    if nm=='clay-cube': box((1.6,1.6,1.6),.32,mat((.62,.12,.07),.55),rot=(.5,.3,.7))
    if nm=='key':
        box((1.9,1.9,.55),.2,mat((.86,.85,.82),.5),rot=(.75,0,.45)); 
    if nm=='folder':
        g=mat((.70,.42,.10),.7); p=mat((.93,.92,.88),.8)
        r=(math.radians(-14),0,math.radians(18))
        box((2.3,.06,1.65),.05,g,(0,.25,0),r); box((.8,.06,.4),.05,g,(-.72,.05,.9),r)
        for i in range(3): box((2.0,.02,1.5),.01,p,(.04*i,.12-.07*i,.22+.07*(2-i)),(r[0],.03*(i-1),r[2]))
        box((2.3,.06,1.35),.05,g,(.05,-.22,-.16),(math.radians(-4),0,r[2]))
    bpy.context.scene.render.filepath=f'{out}/{nm}.png'; bpy.ops.render.render(write_still=True)
