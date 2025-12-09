import bpy

# -----------------------------------------------------------
# Operator
# -----------------------------------------------------------
class OBJECT_OT_optimize_vertices(bpy.types.Operator):
    bl_idname = "object.optimize_vertices"
    bl_label = "Optimize Mesh"
    bl_description = "Reduce mesh vertex count using Decimate Modifier"

    def execute(self, context):
        obj = context.active_object

        if not obj or obj.type != 'MESH':
            self.report({'ERROR'}, "Select a mesh object")
            return {'CANCELLED'}

        ratio = context.scene.optimize_ratio

        # Remove existing decimate modifiers
        for mod in obj.modifiers:
            if mod.type == 'DECIMATE':
                obj.modifiers.remove(mod)

        # Add new decimate modifier
        dec = obj.modifiers.new("OptimizerDecimate", "DECIMATE")
        dec.ratio = ratio

        bpy.ops.object.modifier_apply(modifier=dec.name)

        self.report({'INFO'}, f"Optimized mesh with ratio {ratio}")
        return {'FINISHED'}


# -----------------------------------------------------------
# UI Panel (N-Panel)
# -----------------------------------------------------------
class OPTIMIZER_PT_panel(bpy.types.Panel):
    bl_label = "Vertex Optimizer"
    bl_idname = "OPTIMIZER_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Optimizer'     # <-- THIS CREATES THE TAB

    def draw(self, context):
        layout = self.layout
        layout.label(text="Reduction Settings")
        layout.prop(context.scene, "optimize_ratio")
        layout.operator("object.optimize_vertices", icon="MOD_DECIM")


# -----------------------------------------------------------
# Register all things
# -----------------------------------------------------------
classes = (
    OBJECT_OT_optimize_vertices,
    OPTIMIZER_PT_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.optimize_ratio = bpy.props.FloatProperty(
        name="Reduction Ratio",
        description="Lower = stronger reduction",
        default=0.3,
        min=0.01,
        max=1.0,
    )

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

    del bpy.types.Scene.optimize_ratio
