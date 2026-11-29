from PySide6 import QtWidgets, QtCore, QtGui
from shiboken6 import wrapInstance
import maya.OpenMayaUI as omui
import maya.cmds as cmds
from pathlib import Path
import importlib
from Maya_To_Unreal_Exporter import exporter
importlib.reload(exporter)

ICON_PATH = Path(__file__).parent / 'icon'


class UnrealExporterDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent=parent)

        self.setWindowTitle('Maya to Unreal Exporter')
        self.resize(360, 340)
        self.setStyleSheet('''
            QDialog {
                background-color: #B192D6;
                color: #2D1B4E;
                font-family: Segoe UI, Tahoma, sans-serif;
            }
            QGroupBox {
                background-color: #C8E3AD;
                border: 2px solid #9DBE7D;
                border-radius: 12px;
                margin-top: 8px;
                padding: 10px;
                font-weight: bold;
                color: #2D1B4E;
            }
            QLabel {
                font-weight: bold;
                color: #2D1B4E;
            }
            QLineEdit {
                background-color: #FFFFFF;
                color: #2D1B4E;
                border: 2px solid #7D51A7;
                border-radius: 6px;
                padding: 4px 6px;
                font-weight: bold;
            }
            QComboBox {
                background-color: #A379C9;
                color: #FFFFFF;
                border: 1px solid #7D51A7;
                border-radius: 6px;
                padding: 5px;
                font-weight: bold;
            }
            QComboBox:hover {
                background-color: #8E60B8;
            }
            QComboBox QAbstractItemView {
                background-color: #FFFFFF;
                color: #2D1B4E;
                selection-background-color: #A379C9;
                selection-color: #FFFFFF;
            }
            QCheckBox {
                font-weight: bold;
                color: #2D1B4E;
                spacing: 6px;
            }
            QCheckBox::indicator {
                width: 16px;
                height: 16px;
                border: 2px solid #2D1B4E;
                border-radius: 4px;
                background-color: #FFFFFF;
            }
            QCheckBox::indicator:checked {
                background-color: #2D1B4E;
            }
            QPushButton {
                background-color: #7DA2C8;
                color: #1A2B4C;
                border-radius: 6px;
                padding: 6px 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #92B6DC;
            }
            QPushButton#exportBtn {
                background-color: #6B4C9A;
                color: #FFFFFF;
                padding: 8px;
            }
            QPushButton#exportBtn:hover {
                background-color: #8261B5;
            }
        ''')

        self.main_layout = QtWidgets.QVBoxLayout()
        self.setLayout(self.main_layout)

        self.initMovieWidget()
        self.initNamingWidget()
        self.initOptionsWidget()
        self.initPathWidget()
        self.initBottomButtonsWidget()

        self.main_layout.addStretch()

    def initMovieWidget (self):
        self.movie_layout = QtWidgets.QVBoxLayout()
        self.main_layout.addLayout(self.movie_layout)

        self.file_movie = QtGui.QMovie(str(ICON_PATH / 'title.gif'))
        self.movie_label = QtWidgets.QLabel()
        self.movie_label.setMovie(self.file_movie)
        self.movie_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.file_movie.start()

        self.movie_layout.addWidget(self.movie_label)
        
    def initNamingWidget(self):
        self.naming_box = QtWidgets.QGroupBox()
        self.naming_layout = QtWidgets.QHBoxLayout()
        self.naming_box.setLayout(self.naming_layout)

        self.prefix_label = QtWidgets.QLabel('Asset Prefix :')
        self.prefix_combo = QtWidgets.QComboBox()
        self.prefix_combo.addItems(['SM_', 'SK_', 'None'])

        self.naming_layout.addWidget(self.prefix_label)
        self.naming_layout.addWidget(self.prefix_combo)
        self.main_layout.addWidget(self.naming_box)

    def initOptionsWidget(self):
        self.opt_box = QtWidgets.QGroupBox()
        self.opt_layout = QtWidgets.QVBoxLayout()
        self.opt_box.setLayout(self.opt_layout)

        self.opt_label = QtWidgets.QLabel('Mesh Preparation :')
        self.opt_layout.addWidget(self.opt_label)

        self.cb_history = QtWidgets.QCheckBox('Delete Construction History')
        self.cb_freeze = QtWidgets.QCheckBox('Freeze Transformations')
        self.cb_origin = QtWidgets.QCheckBox('Move Pivot to Bottom & Origin (0,0,0)')

        for cb in [self.cb_history, self.cb_freeze, self.cb_origin]:
            cb.setChecked(True)
            self.opt_layout.addWidget(cb)

        self.main_layout.addWidget(self.opt_box)

    def initPathWidget(self):
        self.path_box = QtWidgets.QGroupBox()
        self.path_layout = QtWidgets.QVBoxLayout()
        self.path_box.setLayout(self.path_layout)

        self.path_label = QtWidgets.QLabel('Export Folder :')
        self.path_layout.addWidget(self.path_label)

        self.browse_layout = QtWidgets.QHBoxLayout()
        self.path_line = QtWidgets.QLineEdit()
        self.path_line.setPlaceholderText('Select Folder To Export')
        
        self.pb_browse = QtWidgets.QPushButton('Browse...')
        self.pb_browse.clicked.connect(self.onClickBrowse)

        self.browse_layout.addWidget(self.path_line)
        self.browse_layout.addWidget(self.pb_browse)
        self.path_layout.addLayout(self.browse_layout)

        self.main_layout.addWidget(self.path_box)

    def initBottomButtonsWidget(self):
        self.btn_layout = QtWidgets.QHBoxLayout()

        self.pb_export = QtWidgets.QPushButton('Export Selected')
        self.pb_export.setObjectName('exportBtn')
        self.pb_export.clicked.connect(self.onClickExport)

        self.pb_close = QtWidgets.QPushButton('Close')
        self.pb_close.clicked.connect(self.close)

        self.btn_layout.addWidget(self.pb_export, 1) 
        self.btn_layout.addWidget(self.pb_close, 1)
        self.main_layout.addLayout(self.btn_layout)

    def onClickBrowse(self):
        folder = QtWidgets.QFileDialog.getExistingDirectory(self, 'Select Export Folder')
        if folder:
            self.path_line.setText(folder)

    def onClickExport(self):
        output_folder = self.path_line.text().strip()
        if not output_folder:
            cmds.warning('Please select an output folder first.')
            return

        prefix_text = self.prefix_combo.currentText()
        prefix = '' if prefix_text == 'None' else prefix_text
        
        del_hist = self.cb_history.isChecked()
        freeze = self.cb_freeze.isChecked()
        move_orig = self.cb_origin.isChecked()

        exported = exporter.exportToUnreal(
            output_folder=output_folder,
            prefix=prefix,
            del_history=del_hist,
            freeze=freeze,
            move_origin=move_orig
        )

        if exported:
            cmds.inViewMessage(
                amg=f'Successfully exported <hl>{len(exported)}</hl> file(s)!',
                pos='midCenter',
                fade=True
            )


def run():
    global unreal_exporter_ui
    try:
        unreal_exporter_ui.close()
    except:
        pass

    main_window = omui.MQtUtil.mainWindow()
    parent_widget = wrapInstance(int(main_window), QtWidgets.QWidget)

    unreal_exporter_ui = UnrealExporterDialog(parent=parent_widget)
    unreal_exporter_ui.show()