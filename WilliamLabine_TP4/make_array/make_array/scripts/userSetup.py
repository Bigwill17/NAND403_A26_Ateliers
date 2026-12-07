from maya import cmds

def _init_make_array():
    from make_array import shelf
    shelf.create_shelf()

if not cmds.about(batch=True):
    cmds.evalDeferred(_init_make_array)