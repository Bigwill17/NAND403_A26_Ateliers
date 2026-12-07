from maya import cmds
from maya import mel


def create_shelf():
    shelf_name = "MakeArray"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exists=True):
        buttons = cmds.shelfLayout(shelf_name, query=True, childArray=True) or []
        for button in buttons:
            cmds.deleteUI(button)
    else:
        cmds.shelfLayout(shelf_name, parent=top_shelf)

    cmds.shelfButton(
        parent=shelf_name,
        label="MakeArray",
        annotation="Ouvrir Make Array",
        image1="make_array.png",
        imageOverlayLabel="Array",
        command="import make_array.my_main; make_array.my_main.main()",
        sourceType="python",
    )