import os
import sys
from PySide6.QtWidgets import (QWidget,
                               QVBoxLayout,
                               QLabel,
                               QPushButton,
                               QSpinBox,
                               QDoubleSpinBox,
                               QSlider,
                               QGroupBox,
                               QGridLayout,
                               QTabWidget,
                               QCheckBox,
                               QComboBox,
                               QStackedWidget)
import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance
from PySide6.QtCore import Qt

#Fonction pour mettre la fenêtre always on top
def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)

#On trouve le path du dossier dans lequel se trouve ce même fichier
absolute_folder_path = os.path.dirname(os.path.abspath(__file__))

#On ajoute le path aux paths auxquels sys a accès
sys.path.append(absolute_folder_path)

#On importe le fichier qui fait les arrays
import my_array as array

#On reload le fichier array pour que Maya ne perde pas la tête
import importlib
importlib.reload(array)

#Notre classe principale de widget avec toutes les options pour créer les arrays
class ArrayMakerUi(QWidget):
    def __init__(self):
        #Initialisation de mon widget avec la fonction always on top
        super().__init__(maya_main_window())
        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Array Maker")
        self.setMinimumWidth(500)

        #Déclaration de variables qui seront utilisées tout au long de la création des arrays
        self.created_shapes = []
        self.merged_result = []

        #Création du widget Array Maker
        self.create_ui()

    def import_suzanne(self):
        array.import_suzanne()

    #Fonction unique qui redirige tous les paramètres d'entrée dans la fonction du fichier array
    #Je l'ai une fois ici, et c'est acheminé là où il faut automatiquement
    #Ça évite d'écrire tous ces paramètres plusieurs fois, pour l'array en ligne, pour l'array en crecle, etc.
    def select_array(self):
        array.select_array(self,
                           self.line_array_combobox.currentIndex(),
                           self.line_x_count_spin.value(),
                           self.line_y_count_spin.value(),
                           self.line_z_count_spin.value(),
                           self.line_x_offset_spin.value(),
                           self.line_y_offset_spin.value(),
                           self.line_z_offset_spin.value(),
                           self.line_start_x_trans_spin.value(),
                           self.line_end_x_trans_spin.value(),
                           self.line_start_y_trans_spin.value(),
                           self.line_end_y_trans_spin.value(),
                           self.line_start_z_trans_spin.value(),
                           self.line_end_z_trans_spin.value(),
                           self.line_start_x_rot_spin.value(),
                           self.line_end_x_rot_spin.value(),
                           self.line_start_y_rot_spin.value(),
                           self.line_end_y_rot_spin.value(),
                           self.line_start_z_rot_spin.value(),
                           self.line_end_z_rot_spin.value(),
                           self.line_start_scale_spin.value(),
                           self.line_end_scale_spin.value(),
                           self.circle_r_count_spin.value(),
                           self.circle_y_count_spin.value(),
                           self.circle_center_distance_spin.value(),
                           self.circle_r_offset_spin.value(),
                           self.circle_y_offset_spin.value(),
                           self.circle_start_x_trans_spin.value(),
                           self.circle_end_x_trans_spin.value(),
                           self.circle_start_y_trans_spin.value(),
                           self.circle_end_y_trans_spin.value(),
                           self.circle_start_z_trans_spin.value(),
                           self.circle_end_z_trans_spin.value(),
                           self.circle_start_x_rot_spin.value(),
                           self.circle_end_x_rot_spin.value(),
                           self.circle_start_y_rot_spin.value(),
                           self.circle_end_y_rot_spin.value(),
                           self.circle_start_z_rot_spin.value(),
                           self.circle_end_z_rot_spin.value(),
                           self.circle_start_scale_spin.value(),
                           self.circle_end_scale_spin.value(),
                           self.trans_random_slider.value(),
                           self.rot_random_slider.value(),
                           self.scale_random_slider.value(),
                           self.seed_spinbox.value(),
                           self.random_min_x_trans_spin.value(),
                           self.random_max_x_trans_spin.value(),
                           self.random_min_y_trans_spin.value(),
                           self.random_max_y_trans_spin.value(),
                           self.random_min_z_trans_spin.value(),
                           self.random_max_z_trans_spin.value(),
                           self.random_min_x_rot_spin.value(),
                           self.random_max_x_rot_spin.value(),
                           self.random_min_y_rot_spin.value(),
                           self.random_max_y_rot_spin.value(),
                           self.random_min_z_rot_spin.value(),
                           self.random_max_z_rot_spin.value(),
                           self.random_min_scale_spin.value(),
                           self.random_max_scale_spin.value(),
                           self.created_shapes)

    #Changement de circle array à line array
    def go_to_line_array_ui(self):
        self.array_stackedwidget.setCurrentIndex(0)
        self.line_array_combobox.setCurrentIndex(0)
        self.select_array()

    #Changement de line array à circle array
    def go_to_circle_array_ui(self):
        self.array_stackedwidget.setCurrentIndex(1)
        self.circle_array_combobox.setCurrentIndex(1)
        self.select_array()

    #On set les trois sliders de transforms à la valeur du uniform_slider
    def update_sliders(self, trans_slider, rot_slider, scale_slider, uniform_slider):
        trans_slider.setValue(uniform_slider.value())
        rot_slider.setValue(uniform_slider.value())
        scale_slider.setValue(uniform_slider.value())

    #Création de QLabel avec les paramètres demandés
    def create_label(self, text, gridlayout, row, column):
        this_label = QLabel(text)
        gridlayout.addWidget(this_label, row, column)
        return this_label

    #Création de QPushButton avec les paramètres demandés
    def create_button(self, text, gridlayout, row, column):
        this_button = QPushButton(text)
        gridlayout.addWidget(this_button, row, column)
        return this_button

    #Création de QSpinBox avec les paramètres demandés
    def create_spinbox(self, min, max, value, gridlayout, row, column,):
        this_spinbox = QSpinBox()
        this_spinbox.setRange(min, max)
        this_spinbox.setValue(value)
        this_spinbox.valueChanged.connect(self.select_array)
        gridlayout.addWidget(this_spinbox, row, column)
        return this_spinbox

    #Création de QDoubleSpinBox avec les paramètres demandés
    def create_doublespinbox(self, min, max, value, gridlayout, row, column):
        this_doublespinbox = QDoubleSpinBox()
        this_doublespinbox.setRange(min, max)
        this_doublespinbox.setValue(value)
        this_doublespinbox.valueChanged.connect(self.select_array)
        gridlayout.addWidget(this_doublespinbox, row, column)
        return this_doublespinbox

    #Création de QSlider avec les paramètres demandés
    def create_slider(self, min, max, gridlayout, row, column):
        this_slider = QSlider()
        this_slider.setRange(min, max)
        this_slider.setOrientation(Qt.Horizontal)
        this_slider.valueChanged.connect(self.select_array)
        gridlayout.addWidget(this_slider, row, column)
        return this_slider

    #Création de QCheckBox avec les paramètres demandés
    def create_checkbox(self, gridlayout, row, column):
        this_checkbox = QCheckBox()
        gridlayout.addWidget(this_checkbox, row, column)
        return this_checkbox

    #Création de QComboBox avec les paramètres demandés
    def create_combobox(self, item01, item02, gridlayout, row, column):
        this_combobox = QComboBox()
        this_combobox.addItems([item01, item02])
        gridlayout.addWidget(this_combobox, row, column)
        return this_combobox

    #Création de QGroupBox avec les paramètres demandés
    def create_groupbox(self, title, gridlayout, groupbox_list):
        this_groupbox = QGroupBox(title)
        this_groupbox.setLayout(gridlayout)
        groupbox_list.append(this_groupbox)
        return this_groupbox

    #On crée le UI!
    def create_ui(self):
        #Création du layout de mon widget
        self.layout = QVBoxLayout(self)

        #Ajout des tabs dans mon ui
        self.tabs = QTabWidget()
        self.layout.addWidget(self.tabs)


        #Création et arrangement de la tab pour faire de l'array en ligne
        #====================================================================================================

        #On crée la tab pour les arrays
        self.tab_array = QWidget()
        self.layout_array = QVBoxLayout(self.tab_array)
        self.tabs.addTab(self.tab_array, "Array")

        #Ajout du stackedwidget pour les array en ligne ou en cercle
        self.array_stackedwidget = QStackedWidget()
        self.layout_array.addWidget(self.array_stackedwidget)

        #On crée la page d'array en ligne
        self.line_array = QWidget()
        self.line_array_layout = QVBoxLayout(self.line_array)

        #On crée la liste qui contiendra toutes les groupbox des arrays en ligne
        line_array_groupbox_list = []


        #Ajout du groupbox avec le dropdown menu
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du type d'array
        self.line_array_type_gridlayout = QGridLayout()

        #On crée le dropdown menu
        self.line_array_combobox = self.create_combobox("Array in a line", "Array in a circle", self.line_array_type_gridlayout, 0, 0)
        self.line_array_combobox.currentIndexChanged.connect(self.go_to_circle_array_ui)

        #On crée la box dans laquelle se trouve le dropdown menu
        self.line_array_type_groupbox = self.create_groupbox("Array Type", self.line_array_type_gridlayout, line_array_groupbox_list)


        #Ajout du groupbox avec le nombre d'itérations dans l'array en ligne
        #----------------------------------------------------------------------------------------------------
        
        #On crée le layout qui contiendra le groupbox des counts X, Y et Z
        self.line_count_gridlayout = QGridLayout()

        #On crée les spinbox de counts X, Y et Z
        self.line_x_count_label = self.create_label("X Amount", self.line_count_gridlayout, 0, 0)
        self.line_x_count_spin = self.create_spinbox(1, 99, 1, self.line_count_gridlayout, 0, 1)

        self.line_y_count_label = self.create_label("Y Amount", self.line_count_gridlayout, 1, 0)
        self.line_y_count_spin = self.create_spinbox(1, 99, 1, self.line_count_gridlayout, 1, 1)

        self.line_z_count_label = self.create_label("Z Amount", self.line_count_gridlayout, 2, 0)
        self.line_z_count_spin = self.create_spinbox(1, 99, 1, self.line_count_gridlayout, 2, 1)

        #On crée la box dans laquelle se trouve les counts
        self.line_count_groupbox = self.create_groupbox("Count", self.line_count_gridlayout, line_array_groupbox_list)


        #Ajout du groupbox avec les offset X, Y et Z
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox des offsets X, Y et Z
        self.line_offsets_gridlayout = QGridLayout()

        #On crée les spinbox d'offsets
        self.line_x_offset_label = self.create_label("X Offset", self.line_offsets_gridlayout, 0, 0)
        self.line_x_offset_spin = self.create_doublespinbox(-9999, 9999, 1, self.line_offsets_gridlayout, 0, 1)

        self.line_y_offset_label = self.create_label("Y Offset", self.line_offsets_gridlayout, 1, 0)
        self.line_y_offset_spin = self.create_doublespinbox(-9999, 9999, 1, self.line_offsets_gridlayout, 1, 1)

        self.line_z_offset_label = self.create_label("Z Offset", self.line_offsets_gridlayout, 2, 0)
        self.line_z_offset_spin = self.create_doublespinbox(-9999, 9999, 1, self.line_offsets_gridlayout, 2, 1)

        #On crée la box dans laquelle se trouve les offsets
        self.line_offsets_groupbox = self.create_groupbox("Offsets", self.line_offsets_gridlayout, line_array_groupbox_list)


        #Ajout de configurations start/end pour la translation de l'array en ligne
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du start/end translation
        self.line_startend_trans_gridlayout = QGridLayout()

        #On crée les spinbox du start/end translation
        self.line_start_x_trans_label = self.create_label("Start X Translation", self.line_startend_trans_gridlayout, 0, 0)
        self.line_start_x_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_trans_gridlayout, 0, 1)
        self.line_end_x_trans_label = self.create_label("End X Translation", self.line_startend_trans_gridlayout, 0, 2)
        self.line_end_x_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_trans_gridlayout, 0, 3)

        self.line_start_y_trans_label = self.create_label("Start Y Translation", self.line_startend_trans_gridlayout, 1, 0)
        self.line_start_y_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_trans_gridlayout, 1, 1)
        self.line_end_y_trans_label = self.create_label("End Y Translation", self.line_startend_trans_gridlayout, 1, 2)
        self.line_end_y_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_trans_gridlayout, 1, 3)

        self.line_start_z_trans_label = self.create_label("Start Z Translation", self.line_startend_trans_gridlayout, 2, 0)
        self.line_start_z_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_trans_gridlayout, 2, 1)
        self.line_end_z_trans_label = self.create_label("End Z Translation", self.line_startend_trans_gridlayout, 2, 2)
        self.line_end_z_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_trans_gridlayout, 2, 3)

        #On crée la box dans laquelle se trouve le start/end translation
        self.line_startend_trans_groupbox = self.create_groupbox("Start/End Translation", self.line_startend_trans_gridlayout, line_array_groupbox_list)


        #Ajout de configurations start/end pour la rotation de l'array en ligne
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du start/end rotation
        self.line_startend_rot_gridlayout = QGridLayout()

        #On crée les spinbox du start/end rotation
        self.line_start_x_rot_label = self.create_label("Start X Rotation", self.line_startend_rot_gridlayout, 0, 0)
        self.line_start_x_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_rot_gridlayout, 0, 1)
        self.line_end_x_rot_label = self.create_label("End X Rotation", self.line_startend_rot_gridlayout, 0, 2)
        self.line_end_x_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_rot_gridlayout, 0, 3)

        self.line_start_y_rot_label = self.create_label("Start Y Rotation", self.line_startend_rot_gridlayout, 1, 0)
        self.line_start_y_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_rot_gridlayout, 1, 1)
        self.line_end_y_rot_label = self.create_label("End Y Rotation", self.line_startend_rot_gridlayout, 1, 2)
        self.line_end_y_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_rot_gridlayout, 1, 3)

        self.line_start_z_rot_label = self.create_label("Start Z Rotation", self.line_startend_rot_gridlayout, 2, 0)
        self.line_start_z_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_rot_gridlayout, 2, 1)
        self.line_end_z_rot_label = self.create_label("End Z Rotation", self.line_startend_rot_gridlayout, 2, 2)
        self.line_end_z_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.line_startend_rot_gridlayout, 2, 3)

        #On crée la box dans laquelle se trouve le start/end rotation
        self.line_startend_rot_groupbox = self.create_groupbox("Start/End Rotation", self.line_startend_rot_gridlayout, line_array_groupbox_list)


        #Ajout de configurations start/end pour le scale de l'array en ligne
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du start/end scale
        self.line_startend_scale_gridlayout = QGridLayout()

        #On crée les spinbox du start/end scale
        self.line_start_scale_label = self.create_label("Start Scale", self.line_startend_scale_gridlayout, 0, 0)
        self.line_start_scale_spin = self.create_doublespinbox(-9999, 9999, 1, self.line_startend_scale_gridlayout, 0, 1)

        self.line_end_scale_label = self.create_label("End Scale", self.line_startend_scale_gridlayout, 0, 2)
        self.line_end_scale_spin = self.create_doublespinbox(-9999, 9999, 1, self.line_startend_scale_gridlayout, 0, 3)

        #On crée la box dans laquelle se trouve le start/end scale
        self.line_startend_scale_groupbox = self.create_groupbox("Start/End Scale", self.line_startend_scale_gridlayout, line_array_groupbox_list)


        #Ajout du groupbox avec l'option merge
        #----------------------------------------------------------------------------------------------------
        
        #On crée le layout qui contiendra le groupbox du merge
        self.line_merge_gridlayout = QGridLayout()

        #On crée le checkbox et son label
        self.line_merge_label = self.create_label("Merge Geometry", self.line_merge_gridlayout, 0, 0)
        self.line_merge_checkbox = self.create_checkbox(self.line_merge_gridlayout, 0, 1)

        #On crée la box dans laquelle se trouve l'option merge
        self.line_merge_groupbox = self.create_groupbox("Merge", self.line_merge_gridlayout, line_array_groupbox_list)


        #Ajout des boutons pour confirmer ou infirmer l'array en ligne
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra les deux boutons
        self.line_buttons_gridlayout = QGridLayout()

        #On crée le bouton de confirmation et d'infirmation
        self.line_accept_button = self.create_button("Accept", self.line_buttons_gridlayout, 0, 1)
        self.line_accept_button.clicked.connect(lambda : array.confirm(self,
                                                                       self.line_merge_checkbox.isChecked(),
                                                                       self.created_shapes,
                                                                       self.merged_result))

        self.line_cancel_button = self.create_button("Cancel", self.line_buttons_gridlayout, 0, 0)
        self.line_cancel_button.clicked.connect(lambda : array.cancel(self,
                                                                      self.created_shapes))
        
        #On crée la box dans laquelle se trouve les boutons
        self.line_buttons_groupbox = self.create_groupbox("Confirmation", self.line_buttons_gridlayout, line_array_groupbox_list)


        #Ajout de tous les groupbox dans le layout d'array en ligne
        #----------------------------------------------------------------------------------------------------

        for groupbox in line_array_groupbox_list:
            self.line_array_layout.addWidget(groupbox)


        #Création et arrangement de la tab pour faire l'array en cercle
        #====================================================================================================

        #On crée la page d'array en cercle
        self.circle_array = QWidget()
        self.circle_array_layout = QVBoxLayout(self.circle_array)

        #On crée la liste qui contiendra toutes les groupbox de l'array en cercle
        circle_array_groupbox_list = []


        #Ajout du groupbox avec le dropdown menu
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du type d'array
        self.circle_array_type_gridlayout = QGridLayout()

        #On crée le dropdown menu
        self.circle_array_combobox = self.create_combobox("Array in a line", "Array in a circle", self.circle_array_type_gridlayout, 0, 0)
        self.circle_array_combobox.setCurrentIndex(1)
        self.circle_array_combobox.currentIndexChanged.connect(self.go_to_line_array_ui)

        #On crée la box dans laquelle se trouve le dropdown menu
        self.circle_array_type_groupbox = self.create_groupbox("Array Type", self.circle_array_type_gridlayout, circle_array_groupbox_list)


        #Ajout du groupbox avec le nombre d'itérations dans l'array en cercle
        #----------------------------------------------------------------------------------------------------
        
        #On crée le layout qui contiendra le groupbox des counts R et Y
        self.circle_count_gridlayout = QGridLayout()

        #On crée les spinbox de counts R et Y
        self.circle_r_count_label = self.create_label("Around Circle Amount", self.circle_count_gridlayout, 0, 0)
        self.circle_r_count_spin = self.create_spinbox(1, 99, 1, self.circle_count_gridlayout, 0, 1)

        self.circle_y_count_label = self.create_label("Y Amount", self.circle_count_gridlayout, 1, 0)
        self.circle_y_count_spin = self.create_spinbox(1, 99, 1, self.circle_count_gridlayout, 1, 1)

        #On crée la box dans laquelle se trouve les counts
        self.circle_count_groupbox = self.create_groupbox("Count", self.circle_count_gridlayout, circle_array_groupbox_list)


        #Ajout du groupbox avec les offsets de twist
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox des offsets de twist
        self.circle_offset_gridlayout = QGridLayout()

        #On crée les spinbox de twist
        self.circle_center_distance_label = self.create_label("Distance to Center", self.circle_offset_gridlayout, 0, 0)
        self.circle_center_distance_spin = self.create_doublespinbox(-9999, 9999, 1, self.circle_offset_gridlayout, 0, 1)

        self.circle_r_offset_label = self.create_label("Radius Offset", self.circle_offset_gridlayout, 1, 0)
        self.circle_r_offset_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_offset_gridlayout, 1, 1)
        
        self.circle_y_offset_label = self.create_label("Y Offset", self.circle_offset_gridlayout, 2, 0)
        self.circle_y_offset_spin = self.create_doublespinbox(-9999, 9999, 1, self.circle_offset_gridlayout, 2, 1)

        #On crée la box dans laquelle se trouve les offsets de twist
        self.circle_offset_groupbox = self.create_groupbox("Offsets", self.circle_offset_gridlayout, circle_array_groupbox_list)


        #Ajout de configurations start/end pour la translation de l'array en cercle
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du start/end translation
        self.circle_startend_trans_gridlayout = QGridLayout()

        #On crée les spinbox du start/end translation
        self.circle_start_x_trans_label = self.create_label("Start X Translation", self.circle_startend_trans_gridlayout, 0, 0)
        self.circle_start_x_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_trans_gridlayout, 0, 1)
        self.circle_end_x_trans_label = self.create_label("End X Translation", self.circle_startend_trans_gridlayout, 0, 2)
        self.circle_end_x_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_trans_gridlayout, 0, 3)

        self.circle_start_y_trans_label = self.create_label("Start Y Translation", self.circle_startend_trans_gridlayout, 1, 0)
        self.circle_start_y_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_trans_gridlayout, 1, 1)
        self.circle_end_y_trans_label = self.create_label("End Y Translation", self.circle_startend_trans_gridlayout, 1, 2)
        self.circle_end_y_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_trans_gridlayout, 1, 3)

        self.circle_start_z_trans_label = self.create_label("Start Z Translation", self.circle_startend_trans_gridlayout, 2, 0)
        self.circle_start_z_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_trans_gridlayout, 2, 1)
        self.circle_end_z_trans_label = self.create_label("End Z Translation", self.circle_startend_trans_gridlayout, 2, 2)
        self.circle_end_z_trans_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_trans_gridlayout, 2, 3)

        #On crée la box dans laquelle se trouve le start/end translation
        self.circle_startend_trans_groupbox = self.create_groupbox("Start/End Translation", self.circle_startend_trans_gridlayout, circle_array_groupbox_list)


        #Ajout de configurations start/end pour la rotation de l'array en cercle
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du start/end rotation
        self.circle_startend_rot_gridlayout = QGridLayout()

        #On crée les spinbox du start/end rotation
        self.circle_start_x_rot_label = self.create_label("Start X Rotation", self.circle_startend_rot_gridlayout, 0, 0)
        self.circle_start_x_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_rot_gridlayout, 0, 1)
        self.circle_end_x_rot_label = self.create_label("End X Rotation", self.circle_startend_rot_gridlayout, 0, 2)
        self.circle_end_x_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_rot_gridlayout, 0, 3)

        self.circle_start_y_rot_label = self.create_label("Start Y Rotation", self.circle_startend_rot_gridlayout, 1, 0)
        self.circle_start_y_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_rot_gridlayout, 1, 1)
        self.circle_end_y_rot_label = self.create_label("End Y Rotation", self.circle_startend_rot_gridlayout, 1, 2)
        self.circle_end_y_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_rot_gridlayout, 1, 3)

        self.circle_start_z_rot_label = self.create_label("Start Z Rotation", self.circle_startend_rot_gridlayout, 2, 0)
        self.circle_start_z_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_rot_gridlayout, 2, 1)
        self.circle_end_z_rot_label = self.create_label("End Z Rotation", self.circle_startend_rot_gridlayout, 2, 2)
        self.circle_end_z_rot_spin = self.create_doublespinbox(-9999, 9999, 0, self.circle_startend_rot_gridlayout, 2, 3)

        #On crée la box dans laquelle se trouve le start/end rotation
        self.circle_startend_rot_groupbox = self.create_groupbox("Start/End Rotation", self.circle_startend_rot_gridlayout, circle_array_groupbox_list)


        #Ajout de configurations start/end pour le scale de l'array en cercle
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du start/end scale
        self.circle_startend_scale_gridlayout = QGridLayout()

        #On crée les spinbox du start/end scale
        self.circle_start_scale_label = self.create_label("Start Scale", self.circle_startend_scale_gridlayout, 0, 0)
        self.circle_start_scale_spin = self.create_doublespinbox(-9999, 9999, 1, self.circle_startend_scale_gridlayout, 0, 1)

        self.circle_end_scale_label = self.create_label("End Scale", self.circle_startend_scale_gridlayout, 0, 2)
        self.circle_end_scale_spin = self.create_doublespinbox(-9999, 9999, 1, self.circle_startend_scale_gridlayout, 0, 3)

        #On crée la box dans laquelle se trouve le start/end scale
        self.line_startend_scale_groupbox = self.create_groupbox("Start/End Scale", self.circle_startend_scale_gridlayout, circle_array_groupbox_list)
        

        #Ajout du groupbox avec l'option merge
        #----------------------------------------------------------------------------------------------------
        
        #On crée le layout qui contiendra le groupbox du merge
        self.circle_merge_gridlayout = QGridLayout()

        #On crée le checkbox et son label
        self.circle_merge_label = self.create_label("Merge Geometry", self.circle_merge_gridlayout, 0, 0)
        self.circle_merge_checkbox = self.create_checkbox(self.circle_merge_gridlayout, 0, 1)

        #On crée la box dans laquelle se trouve l'option merge
        self.circle_merge_groupbox = self.create_groupbox("Merge", self.circle_merge_gridlayout, circle_array_groupbox_list)

        
        #Ajout des boutons de confirmation du circle array
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra les deux boutons
        self.circle_buttons_gridlayout = QGridLayout()

        #On crée le bouton de confirmation et d'infirmation
        self.circle_accept_button = self.create_button("Accept", self.circle_buttons_gridlayout, 0, 1)
        self.circle_accept_button.clicked.connect(lambda : array.confirm(self,
                                                                         self.circle_merge_checkbox.isChecked(),
                                                                         self.created_shapes,
                                                                         self.merged_result))
        
        self.circle_cancel_button = self.create_button("Cancel", self.circle_buttons_gridlayout, 0, 0)
        self.circle_cancel_button.clicked.connect(lambda : array.cancel(self,
                                                                        self.created_shapes))

        #On crée la box dans laquelle se trouve les boutons
        self.cine_buttons_groupbox = self.create_groupbox("Confirmation", self.circle_buttons_gridlayout, circle_array_groupbox_list)


        #Ajout de tous les groupbox dans le layout d'array en cercle
        #----------------------------------------------------------------------------------------------------

        for groupbox in circle_array_groupbox_list:
            self.circle_array_layout.addWidget(groupbox)


        #On applique nos deux "pages", nos deux layout, sur le stackedwidget
        #====================================================================================================

        self.array_stackedwidget.addWidget(self.line_array)
        self.array_stackedwidget.addWidget(self.circle_array)


        #Création et arrangement de la tab pour les options de randomness
        #====================================================================================================

        #On crée la tab pour la randomness
        self.tab_random = QWidget()
        self.layout_random = QVBoxLayout(self.tab_random)
        self.tabs.addTab(self.tab_random, "Randomness")

        #On crée la liste qui contiendra toutes les groupbox
        random_groupbox_list = []


        #Ajout de configurations min/max de translation pour la randomness
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du min/max translation
        self.random_minmax_trans_gridlayout = QGridLayout()

        #On crée les spinbox du min/max translation
        self.random_min_x_trans_label = self.create_label("Translation Min X", self.random_minmax_trans_gridlayout, 0, 0)
        self.random_min_x_trans_spin = self.create_doublespinbox(-9999, 9999, -0.5, self.random_minmax_trans_gridlayout, 0, 1)
        self.random_max_x_trans_label = self.create_label("Translation Max X", self.random_minmax_trans_gridlayout, 0, 2)
        self.random_max_x_trans_spin = self.create_doublespinbox(-9999, 9999, 0.5, self.random_minmax_trans_gridlayout, 0, 3)

        self.random_min_y_trans_label = self.create_label("Translation Min Y", self.random_minmax_trans_gridlayout, 1, 0)
        self.random_min_y_trans_spin = self.create_doublespinbox(-9999, 9999, -0.5, self.random_minmax_trans_gridlayout, 1, 1)
        self.random_max_y_trans_label = self.create_label("Translation Max Y", self.random_minmax_trans_gridlayout, 1, 2)
        self.random_max_y_trans_spin = self.create_doublespinbox(-9999, 9999, 0.5, self.random_minmax_trans_gridlayout, 1, 3)

        self.random_min_z_trans_label = self.create_label("Translation Min Z", self.random_minmax_trans_gridlayout, 2, 0)
        self.random_min_z_trans_spin = self.create_doublespinbox(-9999, 9999, -0.5, self.random_minmax_trans_gridlayout, 2, 1)
        self.random_max_z_trans_label = self.create_label("Translation Max Z", self.random_minmax_trans_gridlayout, 2, 2)
        self.random_max_z_trans_spin = self.create_doublespinbox(-9999, 9999, 0.5, self.random_minmax_trans_gridlayout, 2, 3)

        #On crée la box dans laquelle se trouve le min/max translation
        self.random_minmax_trans_groupbox = self.create_groupbox("Translation Min/Max", self.random_minmax_trans_gridlayout, random_groupbox_list)


        #Ajout de configurations min/max de rotation pour la randomness
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du min/max rotation
        self.random_minmax_rot_gridlayout = QGridLayout()

        #On crée les spinbox du min/max rotation
        self.random_min_x_rot_label = self.create_label("Rotation Min X", self.random_minmax_rot_gridlayout, 0, 0)
        self.random_min_x_rot_spin = self.create_doublespinbox(-9999, 9999, -15, self.random_minmax_rot_gridlayout, 0, 1)
        self.random_max_x_rot_label = self.create_label("Rotation Max X", self.random_minmax_rot_gridlayout, 0, 2)
        self.random_max_x_rot_spin = self.create_doublespinbox(-9999, 9999, 15, self.random_minmax_rot_gridlayout, 0, 3)

        self.random_min_y_rot_label = self.create_label("Rotation Min Y", self.random_minmax_rot_gridlayout, 1, 0)
        self.random_min_y_rot_spin = self.create_doublespinbox(-9999, 9999, -15, self.random_minmax_rot_gridlayout, 1, 1)
        self.random_max_y_rot_label = self.create_label("Rotation Max Y", self.random_minmax_rot_gridlayout, 1, 2)
        self.random_max_y_rot_spin = self.create_doublespinbox(-9999, 9999, 15, self.random_minmax_rot_gridlayout, 1, 3)

        self.random_min_z_rot_label = self.create_label("Rotation Min Z", self.random_minmax_rot_gridlayout, 2, 0)
        self.random_min_z_rot_spin = self.create_doublespinbox(-9999, 9999, -15, self.random_minmax_rot_gridlayout, 2, 1)
        self.random_max_z_rot_label = self.create_label("Rotation Max Z", self.random_minmax_rot_gridlayout, 2, 2)
        self.random_max_z_rot_spin = self.create_doublespinbox(-9999, 9999, 15, self.random_minmax_rot_gridlayout, 2, 3)

        #On crée la box dans laquelle se trouve le min/max rotation
        self.random_minmax_rot_groupbox = self.create_groupbox("Rotation Min/Max", self.random_minmax_rot_gridlayout, random_groupbox_list)


        #Ajout de configurations min/max de scale pour la randomness
        #----------------------------------------------------------------------------------------------------

        #On crée le layout qui contiendra le groupbox du min/max de scale
        self.random_minmax_scale_gridlayout = QGridLayout()

        #On crée les spinbox du min/max de scale
        self.random_min_scale_label = self.create_label("Scale Min", self.random_minmax_scale_gridlayout, 0, 0)
        self.random_min_scale_spin = self.create_doublespinbox(-9999, 9999, 0.5, self.random_minmax_scale_gridlayout, 0, 1)
        self.random_max_scale_label = self.create_label("Scale Max", self.random_minmax_scale_gridlayout, 0, 2)
        self.random_max_scale_spin = self.create_doublespinbox(-9999, 9999, 1.5, self.random_minmax_scale_gridlayout, 0, 3)

        #On crée la box dans laquelle se trouve le min/max de scale
        self.random_minmax_scale_groupbox = self.create_groupbox("Scale Min/Max", self.random_minmax_scale_gridlayout, random_groupbox_list)


        #Ajout du groupbox avec les options de randomness
        #----------------------------------------------------------------------------------------------------
        
        #On crée le layout qui contiendra le groupbox du randomness
        self.random_gridlayout = QGridLayout()

        #On crée les sliders pour la randomness de translation, rotation, scale et uniform
        self.trans_random_label = self.create_label("Random Translation", self.random_gridlayout, 0, 0)
        self.trans_random_slider = self.create_slider(0, 100, self.random_gridlayout, 0, 1)

        self.rot_random_label = self.create_label("Random Rotation", self.random_gridlayout, 1, 0)
        self.rot_random_slider = self.create_slider(0, 100, self.random_gridlayout, 1, 1)

        self.scale_random_label = self.create_label("Random Scale", self.random_gridlayout, 2, 0)
        self.scale_random_slider = self.create_slider(0, 100, self.random_gridlayout, 2, 1)

        self.uniform_random_label = self.create_label("Uniform Random", self.random_gridlayout, 3, 0)
        self.uniform_random_slider = self.create_slider(0, 100, self.random_gridlayout, 3, 1)
        self.uniform_random_slider.valueChanged.connect(lambda : self.update_sliders(self.trans_random_slider,
                                                                                     self.rot_random_slider,
                                                                                     self.scale_random_slider,
                                                                                     self.uniform_random_slider))

        #On crée la spinbox avec la seed pour la randomness
        self.seed_label = self.create_label("Seed", self.random_gridlayout, 4, 0)
        self.seed_spinbox = self.create_spinbox(0, 999, 0, self.random_gridlayout, 4, 1)

        #On crée la box dans laquelle se trouve l'option de randmoness
        self.random_groupbox = self.create_groupbox("Randomness", self.random_gridlayout, random_groupbox_list)


        #Ajout de tous les groupbox dans le layout de randomness
        #----------------------------------------------------------------------------------------------------

        for groupbox in random_groupbox_list:
            self.layout_random.addWidget(groupbox)


        #Création et arrangement de la tab pour importer Suzanne
        #====================================================================================================

        #On crée la tab pour Suzanne
        self.tab_suzanne = QWidget()
        self.layout_suzanne = QVBoxLayout(self.tab_suzanne)
        self.tabs.addTab(self.tab_suzanne, "Suzanne")
        
        
        #Ajout du bouton pour importer Suzanne
        #----------------------------------------------------------------------------------------------------

        #On crée le bouton d'importation de Suzanne
        self.suzanne_button = QPushButton("Import Suzanne")
        self.suzanne_button.clicked.connect(array.import_suzanne)


        #Ajout du groupbox Suzanne dans le layout de Suzanne
        #----------------------------------------------------------------------------------------------------

        self.layout_suzanne.addWidget(self.suzanne_button)