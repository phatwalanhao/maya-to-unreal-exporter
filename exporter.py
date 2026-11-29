import os
import maya.cmds as cmds
import maya.mel as mel

def checkFBXPlugin():
    if not cmds.pluginInfo('fbxmaya', query=True, loaded=True):
        cmds.loadPlugin('fbxmaya')

def prepareModel(obj, del_history=True, freeze=True, move_origin=True):
    old_pos = cmds.xform(obj, query=True, worldSpace=True, translation=True)

    if del_history:
        cmds.delete(obj, constructionHistory=True)

    if freeze:
        cmds.makeIdentity(obj, apply=True, translate=True, rotate=True, scale=True)

    bottom_center = [0, 0, 0]
    if move_origin:
        boxs = cmds.exactWorldBoundingBox(obj)
        center_x = (boxs[0] + boxs[3]) / 2.0
        bottom_y = boxs[1]
        center_z = (boxs[2] + boxs[5]) / 2.0
        bottom_center = [center_x, bottom_y, center_z]

        cmds.xform(obj, worldSpace=True, pivots=bottom_center)
        cmds.move(-center_x, -bottom_y, -center_z, obj, relative=True)
        cmds.makeIdentity(obj, apply=True, translate=True)

    return old_pos, bottom_center

def restoreModel(obj, old_pos, bottom_center):
    cmds.move(bottom_center[0], bottom_center[1], bottom_center[2], obj, relative=True)
    cmds.makeIdentity(obj, apply=True, translate=True)
    cmds.xform(obj, worldSpace=True, pivots=old_pos)

def exportToUnreal(output_folder, prefix='SM_', del_history=True, freeze=True, move_origin=True):
    checkFBXPlugin()

    sel = cmds.ls(sl=True, type='transform')
    if not sel:
        cmds.warning('Please select at least one mesh to export.')
        return []

    export_files = []

    for obj in sel:
        if not cmds.listRelatives(obj, shapes=True, type='mesh'):
            continue

        old_pos, bottom_center = prepareModel(obj, del_history, freeze, move_origin)

        clean_name = obj.split('|')[-1]
        if not clean_name.startswith(prefix):
            file_name = f'{prefix}{clean_name}.fbx'
        else:
            file_name = f'{clean_name}.fbx'

        full_path = os.path.join(output_folder, file_name).replace('\\', '/')

        mel.eval('FBXResetExport;')
        mel.eval('FBXExportSmoothingGroups -v true;')
        mel.eval('FBXExportCameras -v false;')
        mel.eval('FBXExportLights -v false;')

        cmds.select(obj, replace=True)
        cmds.file(full_path, force=True, options='v=0;', type='FBX export', exportSelected=True)  # แก้จุดที่ 5
        export_files.append(full_path)

        if move_origin:
            restoreModel(obj, old_pos, bottom_center)

    cmds.select(sel, replace=True)
    return export_files