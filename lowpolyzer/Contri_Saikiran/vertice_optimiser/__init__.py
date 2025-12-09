bl_info = {
    "name": "Vertex Optimizer",
    "author": "Your Name",
    "version": (1, 0),
    "blender": (4, 0, 0),
    "location": "N-Panel > Optimizer",
    "description": "Reduce mesh vertex count while keeping the shape",
    "category": "Object",
}

import importlib
from . import optimizer

importlib.reload(optimizer)

def register():
    optimizer.register()

def unregister():
    optimizer.unregister()
