import random
import os
from PySide6.QtWidgets import QMessageBox
import maya.cmds as cmds
from contextlib import contextmanager

#Création de la fonction spéciale qui ouvre et ferme un "chunk" avec toutes les lignes de codes choisies
@contextmanager
def ctrlz_chunk():
    #On ouvre le chunk au début
    cmds.undoInfo(openChunk = True)
    try:
        yield
    finally:
        #On s'assure de refermer le chunk!
        cmds.undoInfo(closeChunk = True)

#Sélection d'un bon type d'array selon le type (index du dropdown menu)
def select_array(self,
                 type,
                 line_x_count, line_y_count, line_z_count,
                 line_x_offset, line_y_offset, line_z_offset,
                 line_start_x_trans, line_end_x_trans, line_start_y_trans, line_end_y_trans, line_start_z_trans, line_end_z_trans,
                 line_start_x_rot, line_end_x_rot, line_start_y_rot, line_end_y_rot, line_start_z_rot, line_end_z_rot,
                 line_start_scale, line_end_scale,
                 circle_r_count, circle_y_count,
                 circle_center_distance, circle_r_offset, circle_y_offset,
                 circle_start_x_trans, circle_end_x_trans, circle_start_y_trans, circle_end_y_trans, circle_start_z_trans, circle_end_z_trans,
                 circle_start_x_rot, circle_end_x_rot, circle_start_y_rot, circle_end_y_rot, circle_start_z_rot, circle_end_z_rot,
                 circle_start_scale, circle_end_scale,
                 trans_random, rot_random, scale_random, seed,
                 random_min_x_trans, random_max_x_trans, random_min_y_trans, random_max_y_trans, random_min_z_trans, random_max_z_trans,
                 random_min_x_rot, random_max_x_rot, random_min_y_rot, random_max_y_rot, random_min_z_rot, random_max_z_rot,
                 random_min_scale, random_max_scale,
                 created_shapes):
    if type == 0:
        make_array_in_a_line(self,
                             line_x_count, line_y_count, line_z_count,
                             line_x_offset, line_y_offset, line_z_offset,
                             line_start_x_trans, line_end_x_trans, line_start_y_trans, line_end_y_trans, line_start_z_trans, line_end_z_trans,
                             line_start_x_rot, line_end_x_rot, line_start_y_rot, line_end_y_rot, line_start_z_rot, line_end_z_rot,
                             line_start_scale, line_end_scale,
                             trans_random, rot_random, scale_random, seed,
                             random_min_x_trans, random_max_x_trans, random_min_y_trans, random_max_y_trans, random_min_z_trans, random_max_z_trans,
                             random_min_x_rot, random_max_x_rot, random_min_y_rot, random_max_y_rot, random_min_z_rot, random_max_z_rot,
                             random_min_scale, random_max_scale,
                             created_shapes)
    elif type == 1:
        make_array_in_circle(self,
                             circle_r_count, circle_y_count,
                             circle_center_distance, circle_r_offset, circle_y_offset,
                             circle_start_x_trans, circle_end_x_trans, circle_start_y_trans, circle_end_y_trans, circle_start_z_trans, circle_end_z_trans,
                             circle_start_x_rot, circle_end_x_rot, circle_start_y_rot, circle_end_y_rot, circle_start_z_rot, circle_end_z_rot,
                             circle_start_scale, circle_end_scale,
                             trans_random, rot_random, scale_random, seed,
                             random_min_x_trans, random_max_x_trans, random_min_y_trans, random_max_y_trans, random_min_z_trans, random_max_z_trans,
                             random_min_x_rot, random_max_x_rot, random_min_y_rot, random_max_y_rot, random_min_z_rot, random_max_z_rot,
                             random_min_scale, random_max_scale,
                             created_shapes)

#On fait un array en ligne!
def make_array_in_a_line(self,
                         x_count, y_count, z_count,
                         x_offset, y_offset, z_offset,
                         start_x_trans, end_x_trans, start_y_trans, end_y_trans, start_z_trans, end_z_trans,
                         start_x_rot, end_x_rot, start_y_rot, end_y_rot, start_z_rot, end_z_rot,
                         start_scale, end_scale,
                         trans_random, rot_random, scale_random, seed,
                         random_min_x_trans, random_max_x_trans, random_min_y_trans, random_max_y_trans, random_min_z_trans, random_max_z_trans,
                         random_min_x_rot, random_max_x_rot, random_min_y_rot, random_max_y_rot, random_min_z_rot, random_max_z_rot,
                         random_min_scale, random_max_scale,
                         created_shapes):

    #En utilisant le chunk de control Z, on active toutes nos fonctionnalités
    with ctrlz_chunk():

        #On met un message d'erreur si aucune forme n'est sélectionnée pour faire l'array
        if len(cmds.ls(selection = True, transforms = True)) < 1:

            QMessageBox.warning(self, "Error", "Please select an object to make the array")
            return

        #On set l'objet source (le premier objet sélectionné, normalement le seul)
        selection = cmds.ls(selection = True, transforms = True)
        source = selection[0]

        #On supprime toutes les formes créées au cycle d'avant
        for current_shape in created_shapes:
            cmds.delete(current_shape)
        created_shapes.clear()

        #On set la seed selon la valeur du spinbox
        random.seed(seed)

        #On calcul le nombre total d'itérations
        total_iterations = x_count * y_count * z_count

        #Exécution des boucles pour le line array
        for zIdx in range(z_count):
            for yIdx in range(y_count):
                for xIdx in range(x_count):
                    #On crée une copie de l'objet source
                    copy = cmds.duplicate(source)[0]

                    #On déplace la copie selon le count, la randomness et le start/end
                    cmds.move(x_offset * xIdx + (random.uniform(random_min_x_trans, random_max_x_trans) * trans_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_x_trans) + (len(created_shapes) / max((total_iterations - 1), 1) * end_x_trans)),
                              y_offset * yIdx + (random.uniform(random_min_y_trans, random_max_y_trans) * trans_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_y_trans) + (len(created_shapes) / max((total_iterations - 1), 1) * end_y_trans)),
                              z_offset * zIdx + (random.uniform(random_min_z_trans, random_max_z_trans) * trans_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_z_trans) + (len(created_shapes) / max((total_iterations - 1), 1) * end_z_trans)),
                              copy, relative = True)

                    #On rotationne la copie selon le count, la randomness et le start/end
                    cmds.rotate((random.uniform(random_min_x_rot, random_max_x_rot) * rot_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_x_rot) + (len(created_shapes) / max((total_iterations - 1), 1) * end_x_rot)),
                                (random.uniform(random_min_y_rot, random_max_y_rot) * rot_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_y_rot) + (len(created_shapes) / max((total_iterations - 1), 1) * end_y_rot)),
                                (random.uniform(random_min_z_rot, random_max_z_rot) * rot_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_z_rot) + (len(created_shapes) / max((total_iterations - 1), 1) * end_z_rot)),
                                copy, relative = True)

                    #On calcule un scale uniform qui sera appliqué dans les X, Y et Z
                    random_scale = (random.uniform(random_min_scale - 1, random_max_scale - 1) * scale_random / 100) + 1
                    #On scale la copie selon le count, la randomness et le start/end
                    cmds.scale(random_scale * (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_scale) + (len(created_shapes) / max((total_iterations - 1), 1) * end_scale)),
                               random_scale * (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_scale) + (len(created_shapes) / max((total_iterations - 1), 1) * end_scale)),
                               random_scale * (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_scale) + (len(created_shapes) / max((total_iterations - 1), 1) * end_scale)),
                               copy, relative = True)

                    #On ajoute cette copie à notre liste de formes crées
                    created_shapes.append(copy)

        #On s'assure de toujours avoir l'objet source sélectionné à la fin d'un cycle
        cmds.select(source)

#On fait un array en cercle!
def make_array_in_circle(self,
                         r_count, y_count,
                         center_distance, r_offset, y_offset,
                         start_x_trans, end_x_trans, start_y_trans, end_y_trans, start_z_trans, end_z_trans,
                         start_x_rot, end_x_rot, start_y_rot, end_y_rot, start_z_rot, end_z_rot,
                         start_scale, end_scale,
                         trans_random, rot_random, scale_random, seed,
                         random_min_x_trans, random_max_x_trans, random_min_y_trans, random_max_y_trans, random_min_z_trans, random_max_z_trans,
                         random_min_x_rot, random_max_x_rot, random_min_y_rot, random_max_y_rot, random_min_z_rot, random_max_z_rot,
                         random_min_scale, random_max_scale,
                         created_shapes):

    #En utilisant le chunk de control Z, on active toutes nos fonctionnalités
    with ctrlz_chunk():

        #On met un message d'erreur si aucune forme n'est sélectionnée pour faire l'array
        if len(cmds.ls(selection = True, transforms = True)) < 1:

            QMessageBox.warning(self, "Error", "Please select an object to make the array")
            return
        
        #On set l'objet source (le premier objet sélectionné, normalement le seul)
        selection = cmds.ls(selection = True, transforms = True)
        source = selection[0]

        #On supprime toutes les formes créées au cycle d'avant
        for current_shape in created_shapes:
            cmds.delete(current_shape)
        created_shapes.clear()

        #On va chercher le pivot de notre objet source autour duquel on va tourner
        circle_pivot = cmds.xform(source, query = True, worldSpace = True, rotatePivot = True)

        #On set la seed selon la valeur du spinbox
        random.seed(seed)

        #On calcul le nombre total d'itérations
        total_iterations = r_count * y_count

        #Exécution de la boucle du circle array
        for yIdx in range(y_count):
            for rIdx in range(r_count):
                #On crée une copie de l'objet source
                copy = cmds.duplicate(source)[0]

                #On déplace la copie selon le count, la randomness et le start/end
                cmds.move(center_distance + (random.uniform(random_min_x_trans, random_max_x_trans) * trans_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_x_trans) + (len(created_shapes) / max((total_iterations - 1), 1) * end_x_trans)),
                          y_offset * yIdx + (random.uniform(random_min_y_trans, random_max_y_trans) * trans_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_y_trans) + (len(created_shapes) / max((total_iterations - 1), 1) * end_y_trans)),
                          (random.uniform(random_min_z_trans, random_max_z_trans) * trans_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_z_trans) + (len(created_shapes) / max((total_iterations - 1), 1) * end_z_trans)),
                          copy, relative = True)

                #On rotationne la copie selon le count, la randomness et le start/end
                cmds.rotate((random.uniform(random_min_x_rot, random_max_x_rot) * rot_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_x_rot) + (len(created_shapes) / max((total_iterations - 1), 1) * end_x_rot)),
                            (random.uniform(random_min_y_rot, random_max_y_rot) * rot_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_y_rot) + (len(created_shapes) / max((total_iterations - 1), 1) * end_y_rot)),
                            (random.uniform(random_min_z_rot, random_max_z_rot) * rot_random / 100) + (((1 - (len(created_shapes) / max((total_iterations - 1), 1))) * start_z_rot) + (len(created_shapes) / max((total_iterations - 1), 1) * end_z_rot)),
                            copy, relative = True)
                #On rotationne ensuite selon l'objet source, pour que les copies tournent autour
                cmds.rotate(0, (360 * rIdx / r_count) + (r_offset * yIdx), 0, copy, pivot = circle_pivot, relative = True)

                #On calcule un scale uniform qui sera appliqué dans les X, Y et Z
                random_scale = (random.uniform(random_min_scale - 1, random_max_scale - 1) * scale_random / 100) + 1
                #On scale la copie selon le count, la randomness et le start/end
                cmds.scale(random_scale * (((1 - (len(created_shapes) / total_iterations)) * start_scale) + (len(created_shapes) / total_iterations * end_scale)),
                           random_scale * (((1 - (len(created_shapes) / total_iterations)) * start_scale) + (len(created_shapes) / total_iterations * end_scale)),
                           random_scale * (((1 - (len(created_shapes) / total_iterations)) * start_scale) + (len(created_shapes) / total_iterations * end_scale)),
                           copy, relative = True)

                #On ajoute cette copie à notre liste de formes crées
                created_shapes.append(copy)

        #On s'assure de toujours avoir l'objet source sélectionné à la fin d'un cycle
        cmds.select(source)

#On confirme la création de l'array
def confirm(self, merge, created_shapes, merged_result):

    #En utilisant le chunk de control Z, on active toutes nos fonctionnalités
    with ctrlz_chunk():

        #On set l'objet source, on le supprimera après
        selection = cmds.ls(selection = True, transforms = True)

        #On merge si l'option de merge est cochée
        if merge == True:
            if len(created_shapes) >= 2:
                merged_result.extend(cmds.polyUnite(created_shapes, name = "Merged_Result", ch = False))
                created_shapes.clear()

            #On met un message d'erreur si l'array est trop petit pour merge quoique ce soit
            else:
                QMessageBox.warning(self, "Error", "You need at least an array of 2 to merge")
                return

        #On supprime l'objet source
        cmds.delete(selection[0])

        #On ferme le widget
        self.close()

#On annule la création de l'array
def cancel(self, created_shapes):

    #En utilisant le chunk de control Z, on active toutes nos fonctionnalités
    with ctrlz_chunk():

        #On supprime toutes les formes crées auparavant
        for current_shape in created_shapes:
            cmds.delete(current_shape)
            
        #On ferme le widget
        self.close()

#On importe Suzanne
def import_suzanne():

    #Si Suzanne n'existe pas déjà, on l'importe
    if not cmds.objExists("Suzanne"):
        #On trouve le path du dossier dans lequel se trouve ce même fichier
        absolute_folder_path = os.path.dirname(os.path.abspath(__file__))

        #On greffe le fichier de Suzanne au path
        suzanne_path = os.path.join(absolute_folder_path, "SM_Suzanne.fbx")

        #On importe Suzanne
        cmds.file(suzanne_path, i = True)

        #On freeze les transformations pour que Suzanne soit clean
        cmds.makeIdentity("Suzanne", apply = True, translate = True, rotate = True, scale = True)

        #On sélectionne Suzanne pour être prêt à l'utiliser
        cmds.select("Suzanne")