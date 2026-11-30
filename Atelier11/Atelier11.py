# import math
# from maya import cmds
# from maya import OpenMayaUI as omui
# from PySide6.QtCore import Qt
# from PySide6.QtWidgets import (
#     QDialog,
#     QWidget,
#     QVBoxLayout,
#     QHBoxLayout,
#     QFormLayout,
#     QSlider,
#     QLabel,
#     QPushButton,
# )
# from shiboken6 import wrapInstance

# def maya_main_window():
#     pointer = omui.MQtUtil.mainWindow()
#     return wrapInstance(int(pointer), QWidget)

# class RockMaker(QDialog):
#     def __init__(self):
#         super().__init__(maya_main_window())
#         self.setWindowTitle("Rock Maker")
#         self.setMinimumWidth(260)
#         self.build_ui()
#         self.source = []

#     def build_ui(self):
#         layout = QVBoxLayout(self)
#         form = QFormLayout()
#         layout.addLayout(form)

#         self.subdivisions_slider = self.add_slider(form, "Subdivisions", 4, 64, 20)
#         self.subdivisions_slider.valueChanged.connect(self.make_rock)

#         self.amplitude_slider = self.add_slider(form, "Amplitude", 0, 100, 30, divisor=100)
#         self.amplitude_slider.valueChanged.connect(self.make_rock)

#         self.frequency_slider = self.add_slider(form, "Frequency", 5, 80, 30, divisor=10)
#         self.frequency_slider.valueChanged.connect(self.make_rock)

#         self.seed_slider = self.add_slider(form, "Seed", 0, 100, 0)
#         self.seed_slider.valueChanged.connect(self.make_rock)


#         create_button = QPushButton("Create rock")
#         create_button.clicked.connect(self.make_rock)
#         layout.addWidget(create_button)

#     def add_slider(self, form, name, minimum, maximum, value, divisor=1):
#         slider = QSlider(Qt.Horizontal)
#         slider.setRange(minimum, maximum)
#         slider.setValue(value)

#         value_label = QLabel(f"{value / divisor:g}")
#         value_label.setMinimumWidth(30)
#         slider.valueChanged.connect(lambda v: value_label.setText(f"{v / divisor:g}"))

#         row = QHBoxLayout()
#         row.addWidget(slider)
#         row.addWidget(value_label)
#         form.addRow(name, row)
#         return slider

#     def make_rock(self):
#         self.create_rock(
#             self.subdivisions_slider.value(),
#             self.amplitude_slider.value() / 100,
#             self.frequency_slider.value() / 10,
#             self.seed_slider.value(),
#         )

#     def create_rock(self, subdivisions, amplitude, frequency, seed):

#         # étape 1 : créer une sphère
#         if len(self.source) == 0:
#             self.source.extend(cmds.polySphere(subdivisionsX = subdivisions, subdivisionsY = subdivisions))

#         else:
#             node = cmds.ls(cmds.listHistory(self.source[0]), type = 'polySphere')[0]
#             cmds.setAttr(f"{node}.subdivisionsAxis", subdivisions)
#             cmds.setAttr(f"{node}.subdivisionsHeight", subdivisions)

#         # étape 2 : faire une for loop sur chacun des vertices
#         all_vertex = cmds.ls(f"pSphere1.vtx[*]", flatten = True)

#         for vertex in all_vertex:
#             original_x, original_y, original_z = cmds.xform(vertex, query = True, worldSpace = True, translation = True)
#             cmds.xform(vertex, relative = True, worldSpace = True, translation = (self.get_bump(original_x, original_y, original_z, frequency, seed)[0] * amplitude,
#                                                                                   self.get_bump(original_x, original_y, original_z, frequency, seed)[1] * amplitude,
#                                                                                   self.get_bump(original_x, original_y, original_z, frequency, seed)[2] * amplitude))


#         # étape 3 : déplacer chaque vertex avec un valeur aléatoire (get_bump)
#         pass

#     def get_bump(self, x, y, z, frequency, seed):
#         return (math.sin(x * frequency + seed),
#                 math.sin(y * frequency + seed * 2),
#                 math.sin(z * frequency + seed * 3) / 3)

# def show_tool():
#     global tool_window
#     try:
#         tool_window.close()
#     except Exception:
#         pass
#     tool_window = RockMaker()
#     tool_window.show()

# show_tool()

import math
from maya import cmds
from maya import OpenMayaUI as omui
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QSlider,
    QLabel,
    QPushButton,
)
from shiboken6 import wrapInstance

def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)

class RockMaker(QDialog):
    def __init__(self):
        super().__init__(maya_main_window())
        self.setWindowTitle("Rock Maker")
        self.setMinimumWidth(260)
        self.build_ui()
        self.current_rock = None
        self.x_offset = 0

    def build_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()
        layout.addLayout(form)

        self.subdivisions_slider = self.add_slider(form, "Subdivisions", 4, 64, 20)
        self.subdivisions_slider.valueChanged.connect(self.make_rock)

        self.amplitude_slider = self.add_slider(form, "Amplitude", 0, 100, 30, divisor=100)
        self.amplitude_slider.valueChanged.connect(self.make_rock)

        self.frequency_slider = self.add_slider(form, "Frequency", 5, 80, 30, divisor=10)
        self.frequency_slider.valueChanged.connect(self.make_rock)

        self.seed_slider = self.add_slider(form, "Seed", 0, 100, 0)
        self.seed_slider.valueChanged.connect(self.make_rock)


        create_button = QPushButton("Create rock")
        create_button.clicked.connect(self.new_rock)
        layout.addWidget(create_button)

    def add_slider(self, form, name, minimum, maximum, value, divisor=1):
        slider = QSlider(Qt.Horizontal)
        slider.setRange(minimum, maximum)
        slider.setValue(value)

        value_label = QLabel(f"{value / divisor:g}")
        value_label.setMinimumWidth(30)
        slider.valueChanged.connect(lambda v: value_label.setText(f"{v / divisor:g}"))

        row = QHBoxLayout()
        row.addWidget(slider)
        row.addWidget(value_label)
        form.addRow(name, row)
        return slider

    #On crée une nouvelle roche quand on appuie sur le bouton
    def new_rock(self):
        #On augmente le offset x à chaque nouvelle roche pour les faire apparaître séparées
        self.x_offset = self.x_offset + 3

        #On reset la variable current_rock
        self.current_rock = None

        #On crée une nouvelle roche
        self.make_rock()

    def make_rock(self):
        self.create_rock(
            self.subdivisions_slider.value(),
            self.amplitude_slider.value() / 100,
            self.frequency_slider.value() / 10,
            self.seed_slider.value(),
        )

    def create_rock(self, subdivisions, amplitude, frequency, seed):

        #On efface la roche à chaque round, pour en créer une nouvelle
        if self.current_rock != None:
            cmds.delete(self.current_rock)

        #On crée une nouvelle roche
        self.current_rock = (cmds.polySphere(subdivisionsX = subdivisions, subdivisionsY = subdivisions))

        #On trouve tous les vertex
        all_vertex = cmds.ls(f"{self.current_rock[0]}.vtx[*]", flatten = True)

        #On déplace chaque vertex, un à la fois, selon la fonciton get_bump()
        for vertex in all_vertex:
            original_x, original_y, original_z = cmds.xform(vertex, query = True, worldSpace = True, translation = True)
            cmds.xform(vertex, relative = True, worldSpace = True, translation = (self.get_bump(original_x, original_y, original_z, frequency, seed)* amplitude + self.x_offset,
                                                                                  self.get_bump(original_y, original_z, original_x, frequency, seed)* amplitude,
                                                                                  self.get_bump(original_z, original_x, original_y, frequency, seed)* amplitude))

        pass

    def get_bump(self, x, y, z, frequency, seed):
        return (math.sin(x * frequency + seed) +
                math.sin(y * frequency + seed * 2) +
                math.sin(z * frequency + seed * 3) / 3)

def show_tool():
    global tool_window
    try:
        tool_window.close()
    except Exception:
        pass
    tool_window = RockMaker()
    tool_window.show()

show_tool()