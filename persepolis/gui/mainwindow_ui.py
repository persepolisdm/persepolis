# -*- coding: utf-8 -*-

#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as published by
#    the Free Software Foundation, either version 3 of the License, or
#    (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU General Public License for more details.
#
#    You should have received a copy of the GNU General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
try:
    from PySide6.QtWidgets import QDial, QHeaderView, QPushButton, QComboBox, QMenu, QTreeView, QSplitter, QHBoxLayout, QVBoxLayout, QTableWidgetItem, QAbstractItemView, QToolBar, QMenuBar, QStatusBar, QTableWidget, QMainWindow, QWidget, QFrame, QCheckBox, QLabel
    from PySide6.QtGui import QShortcut, QAction, QCursor, QIcon, QStandardItemModel
    from PySide6.QtCore import QCoreApplication, QEvent, QRect, Qt, QTranslator, QLocale
except ImportError:
    from PyQt5.QtWidgets import QDial, QHeaderView, QShortcut, QPushButton, QComboBox, QTreeView, QSplitter, QHBoxLayout, QVBoxLayout, QMenu, QTableWidgetItem, QAbstractItemView, QToolBar, QMenuBar, QStatusBar, QTableWidget, QAction, QMainWindow, QWidget, QFrame, QCheckBox, QLabel
    from PyQt5.QtGui import QCursor, QIcon, QStandardItemModel
    from PyQt5.QtCore import QCoreApplication, QEvent, QRect, Qt, QTranslator, QLocale

from persepolis.gui import resources
from persepolis.gui.customized_widgets import MyQDateTimeEdit

# align center for items in download table


class QTableWidgetItem(QTableWidgetItem):
    def __init__(self, input):
        super().__init__(input)
        self.setTextAlignment(0x0004 | 0x0080)


class MenuWidget(QPushButton):
    def __init__(self, parent):
        super().__init__()

        self.parent = parent

        icons = ':/' + \
            str(self.parent.persepolis_setting.value('settings/icons')) + '/'

        # translation is provided by the application-wide translator

        # set ui direction
        ui_direction = self.parent.persepolis_setting.value('ui_direction')

        if ui_direction == 'rtl':
            self.setLayoutDirection(Qt.RightToLeft)

        elif ui_direction in 'ltr':
            self.setLayoutDirection(Qt.LeftToRight)

        # creating context menu
        self.menubar = QMenu(self)
        self.setMenu(self.menubar)
        self.setIcon(QIcon(icons + 'menu'))
        self.setStyleSheet("""QPushButton{border: none; background-color: transparent; padding: 0px}""")

        self.fileMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'File'))
        self.editMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Edit'))
        self.viewMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'View'))
        self.downloadMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Download'))
        self.queueMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Queue'))
        self.videoFinderMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Video Finder'))
        self.helpMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Help'))

        self.sortMenu = self.viewMenu.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Sort by'))

        self.videoFinderMenu.addAction(self.parent.videoFinderAddLinkAction)

        self.downloadMenu.addAction(self.parent.stopAllAction)

        self.sortMenu.addAction(self.parent.sort_file_name_Action)

        self.sortMenu.addAction(self.parent.sort_file_size_Action)

        self.sortMenu.addAction(self.parent.sort_first_try_date_Action)

        self.sortMenu.addAction(self.parent.sort_last_try_date_Action)

        self.sortMenu.addAction(self.parent.sort_download_status_Action)

        self.viewMenu.addAction(self.parent.trayAction)

        self.viewMenu.addAction(self.parent.showMenuBarAction)

        self.viewMenu.addAction(self.parent.showSidePanelAction)

        self.viewMenu.addAction(self.parent.minimizeAction)

        self.fileMenu.addAction(self.parent.addlinkAction)

        self.fileMenu.addAction(self.parent.addtextfileAction)

        self.fileMenu.addAction(self.parent.addFromClipboardAction)

        self.downloadMenu.addAction(self.parent.resumeAction)

        self.downloadMenu.addAction(self.parent.pauseAction)

        self.downloadMenu.addAction(self.parent.stopAction)

        self.downloadMenu.addAction(self.parent.propertiesAction)

        self.downloadMenu.addAction(self.parent.progressAction)

        self.fileMenu.addAction(self.parent.openFileAction)

        self.fileMenu.addAction(self.parent.openDownloadFolderAction)

        self.fileMenu.addAction(self.parent.openDefaultDownloadFolderAction)

        self.fileMenu.addAction(self.parent.exitAction)

        self.editMenu.addAction(self.parent.clearAction)

        self.editMenu.addAction(self.parent.removeSelectedAction)

        self.editMenu.addAction(self.parent.deleteSelectedAction)

        self.queueMenu.addAction(self.parent.createQueueAction)

        self.queueMenu.addAction(self.parent.removeQueueAction)

        self.queueMenu.addAction(self.parent.startQueueAction)

        self.queueMenu.addAction(self.parent.stopQueueAction)

        self.queueMenu.addAction(self.parent.moveUpSelectedAction)

        self.queueMenu.addAction(self.parent.moveDownSelectedAction)

        self.editMenu.addAction(self.parent.preferencesAction)

        self.helpMenu.addAction(self.parent.aboutAction)

        self.helpMenu.addAction(self.parent.issueAction)

        self.helpMenu.addAction(self.parent.logAction)

        self.helpMenu.addAction(self.parent.helpAction)

    def retranslateUi(self):
        self.fileMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'File'))
        self.editMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Edit'))
        self.viewMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'View'))
        self.downloadMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Download'))
        self.queueMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Queue'))
        self.videoFinderMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Video Finder'))
        self.helpMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Help'))
        self.sortMenu.setTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Sort by'))

    def changeEvent(self, event):
        if event.type() == QEvent.LanguageChange:
            self.retranslateUi()
        super().changeEvent(event)


# self.viewMenu submenus
# DownloadTableWidget Class adds QMenu to QTableWidget Class
class DownloadTableWidget(QTableWidget):
    def __init__(self, parent):
        super().__init__()

        # set ui direction
        ui_direction = parent.persepolis_setting.value('ui_direction')

        if ui_direction == 'rtl':
            self.setLayoutDirection(Qt.RightToLeft)

        elif ui_direction in 'ltr':
            self.setLayoutDirection(Qt.LeftToRight)

        # creating context menu
        self.tablewidget_menu = QMenu(self)
        self.sendMenu = self.tablewidget_menu.addMenu('')

        # don't wrap items
        self.setWordWrap(False)

    def contextMenuEvent(self, event):
        self.tablewidget_menu.popup(QCursor.pos())


# CategoryTreeView Class adds QMenu to QTreeView
class CategoryTreeView(QTreeView):
    def __init__(self, parent):
        super().__init__()

        # set ui direction
        ui_direction = parent.persepolis_setting.value('ui_direction')

        if ui_direction == 'rtl':
            self.setLayoutDirection(Qt.RightToLeft)

        elif ui_direction in 'ltr':
            self.setLayoutDirection(Qt.LeftToRight)

        # creating context menu
        self.category_tree_menu = QMenu(self)

        # connecting activation  event
        self.activated.connect(parent.categoryTreeSelected)
        self.pressed.connect(parent.categoryTreeSelected)

    def contextMenuEvent(self, event):
        self.category_tree_menu.popup(QCursor.pos())


class MainWindow_Ui(QMainWindow):
    def __init__(self, persepolis_setting):
        super().__init__()
        # MainWindow
        self.persepolis_setting = persepolis_setting

        # set ui direction
        ui_direction = self.persepolis_setting.value('ui_direction')

        if ui_direction == 'rtl':
            self.setLayoutDirection(Qt.RightToLeft)

        elif ui_direction in 'ltr':
            self.setLayoutDirection(Qt.LeftToRight)

        icons = ':/' + \
            str(self.persepolis_setting.value('settings/icons')) + '/'

        self.setWindowTitle(QCoreApplication.translate("mainwindow_ui_tr", "Persepolis Download Manager"))
        self.setWindowIcon(QIcon.fromTheme('persepolis', QIcon(':/com.github.persepolisdm.persepolis.svg')))

        self.centralwidget = QWidget(self)
        self.verticalLayout = QVBoxLayout(self.centralwidget)

        # enable drag and drop
        self.setAcceptDrops(True)

        # frame
        self.frame = QFrame(self.centralwidget)

        # download_table_horizontalLayout
        download_table_horizontalLayout = QHBoxLayout()
        horizontal_splitter = QSplitter(Qt.Horizontal)

        vertical_splitter = QSplitter(Qt.Vertical)

        # category_tree
        self.category_tree_qwidget = QWidget(self)
        category_tree_verticalLayout = QVBoxLayout()
        self.category_tree = CategoryTreeView(self)
        category_tree_verticalLayout.addWidget(self.category_tree)

        self.category_tree_model = QStandardItemModel()
        self.category_tree.setModel(self.category_tree_model)
        category_table_header = [QCoreApplication.translate("mainwindow_ui_tr", 'Category')]

        self.category_tree_model.setHorizontalHeaderLabels(
            category_table_header)
        self.category_tree.header().setStretchLastSection(True)

        self.category_tree.header().setDefaultAlignment(Qt.AlignCenter)

        # queue_panel
        self.queue_panel_widget = QWidget(self)

        queue_panel_verticalLayout_main = QVBoxLayout(self.queue_panel_widget)

        # queue_panel_show_button
        self.queue_panel_show_button = QPushButton(self)

        queue_panel_verticalLayout_main.addWidget(self.queue_panel_show_button)

        # queue_panel_widget_frame
        self.queue_panel_widget_frame = QFrame(self)
        self.queue_panel_widget_frame.setFrameShape(QFrame.StyledPanel)
        self.queue_panel_widget_frame.setFrameShadow(QFrame.Raised)

        queue_panel_verticalLayout_main.addWidget(
            self.queue_panel_widget_frame)

        queue_panel_verticalLayout = QVBoxLayout(self.queue_panel_widget_frame)
        queue_panel_verticalLayout_main.setContentsMargins(50, -1, 50, -1)

        # start_end_frame
        self.start_end_frame = QFrame(self)

        # start time
        start_verticalLayout = QVBoxLayout(self.start_end_frame)
        self.start_checkBox = QCheckBox(self)
        start_verticalLayout.addWidget(self.start_checkBox)

        self.start_frame = QFrame(self)
        self.start_frame.setFrameShape(QFrame.StyledPanel)
        self.start_frame.setFrameShadow(QFrame.Raised)

        start_frame_verticalLayout = QVBoxLayout(self.start_frame)

        self.start_time_qDataTimeEdit = MyQDateTimeEdit(self.start_frame)
        self.start_time_qDataTimeEdit.setDisplayFormat('H:mm')
        start_frame_verticalLayout.addWidget(self.start_time_qDataTimeEdit)

        start_verticalLayout.addWidget(self.start_frame)

        # end time
        self.end_checkBox = QCheckBox(self)
        start_verticalLayout.addWidget(self.end_checkBox)

        self.end_frame = QFrame(self)
        self.end_frame.setFrameShape(QFrame.StyledPanel)
        self.end_frame.setFrameShadow(QFrame.Raised)

        end_frame_verticalLayout = QVBoxLayout(self.end_frame)

        self.end_time_qDateTimeEdit = MyQDateTimeEdit(self.end_frame)
        self.end_time_qDateTimeEdit.setDisplayFormat('H:mm')
        end_frame_verticalLayout.addWidget(self.end_time_qDateTimeEdit)

        start_verticalLayout.addWidget(self.end_frame)

        self.reverse_checkBox = QCheckBox(self)
        start_verticalLayout.addWidget(self.reverse_checkBox)

        queue_panel_verticalLayout.addWidget(self.start_end_frame)

        # limit_after_frame
        self.limit_after_frame = QFrame(self)

        # limit_checkBox
        limit_verticalLayout = QVBoxLayout(self.limit_after_frame)

        # limit_frame
        self.limit_frame = QFrame(self)
        self.limit_frame.setFrameShape(QFrame.StyledPanel)
        self.limit_frame.setFrameShadow(QFrame.Raised)
        limit_verticalLayout.addWidget(self.limit_frame)

        limit_frame_verticalLayout = QVBoxLayout(self.limit_frame)

        # limit_dial and limit_label
        self.limit_dial = QDial(self.limit_frame)
        self.limit_dial.setNotchesVisible(True)
        self.limit_dial.setMaximum(10)
        self.limit_dial.setMinimum(0)
        limit_frame_verticalLayout.addWidget(self.limit_dial)

        self.limit_label = QLabel(self.limit_frame)
        limit_frame_verticalLayout.addWidget(self.limit_label)

        # after_checkBox
        self.after_checkBox = QCheckBox(self)
        limit_verticalLayout.addWidget(self.after_checkBox)

        # after_frame
        self.after_frame = QFrame(self)
        self.after_frame.setFrameShape(QFrame.StyledPanel)
        self.after_frame.setFrameShadow(QFrame.Raised)
        limit_verticalLayout.addWidget(self.after_frame)

        after_frame_verticalLayout = QVBoxLayout(self.after_frame)

        # after_comboBox
        self.after_comboBox = QComboBox(self)
        self.after_comboBox.addItem("")

        after_frame_verticalLayout.addWidget(self.after_comboBox)

        # after_pushButton
        self.after_pushButton = QPushButton(self)
        after_frame_verticalLayout.addWidget(self.after_pushButton)

        queue_panel_verticalLayout.addWidget(self.limit_after_frame)
        category_tree_verticalLayout.addWidget(self.queue_panel_widget)

        # keep_awake_checkBox
        self.keep_awake_checkBox = QCheckBox(self)
        queue_panel_verticalLayout.addWidget(self.keep_awake_checkBox)

        self.category_tree_qwidget.setLayout(category_tree_verticalLayout)
        horizontal_splitter.addWidget(self.category_tree_qwidget)

        # download table widget
        self.download_table_content_widget = QWidget(self)
        download_table_content_widget_verticalLayout = QVBoxLayout(
            self.download_table_content_widget)

        # download_table
        self.download_table = DownloadTableWidget(self)
        vertical_splitter.addWidget(self.download_table)

        horizontal_splitter.addWidget(self.download_table_content_widget)

        self.download_table.setColumnCount(13)
        self.download_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.download_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.download_table.verticalHeader().hide()

        # hide column of GID and column of link.
        self.download_table.setColumnHidden(8, True)
        self.download_table.setColumnHidden(9, True)

        download_table_header = [QCoreApplication.translate("mainwindow_ui_tr", 'File Name'), QCoreApplication.translate("mainwindow_ui_tr", 'Status'), QCoreApplication.translate("mainwindow_ui_tr", 'Size'), QCoreApplication.translate("mainwindow_ui_tr", 'Downloaded'), QCoreApplication.translate("mainwindow_ui_tr", 'Percentage'), QCoreApplication.translate("mainwindow_ui_tr", 'Connections'),
                                 QCoreApplication.translate("mainwindow_ui_tr", 'Transfer Rate'), QCoreApplication.translate("mainwindow_ui_tr", 'Estimated Time Left'), 'Gid', QCoreApplication.translate("mainwindow_ui_tr", 'Link'), QCoreApplication.translate("mainwindow_ui_tr", 'First Try Date'), QCoreApplication.translate("mainwindow_ui_tr", 'Last Try Date'), QCoreApplication.translate("mainwindow_ui_tr", 'Category')]

        self.download_table.setHorizontalHeaderLabels(download_table_header)

        # fixing the size of download_table when window is Maximized!
        self.download_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        self.download_table.horizontalHeader().setStretchLastSection(True)

        horizontal_splitter.setStretchFactor(0, 3)  # category_tree width
        horizontal_splitter.setStretchFactor(1, 10)  # ratio of tables's width

        # video_finder_widget
        self.video_finder_widget = QWidget(self)
        video_finder_horizontalLayout = QHBoxLayout(self.video_finder_widget)

        self.muxing_pushButton = QPushButton(self)
        self.muxing_pushButton.setIcon(QIcon(icons + 'video_finder'))
        video_finder_horizontalLayout.addWidget(self.muxing_pushButton)
        video_finder_horizontalLayout.addSpacing(20)

        video_audio_verticalLayout = QVBoxLayout()

        self.video_label = QLabel(self)
        video_audio_verticalLayout.addWidget(self.video_label)

        self.audio_label = QLabel(self)
        video_audio_verticalLayout.addWidget(self.audio_label)
        video_finder_horizontalLayout.addLayout(video_audio_verticalLayout)

        status_muxing_verticalLayout = QVBoxLayout()

        self.video_finder_status_label = QLabel(self)
        status_muxing_verticalLayout.addWidget(self.video_finder_status_label)

        self.muxing_status_label = QLabel(self)
        status_muxing_verticalLayout.addWidget(self.muxing_status_label)
        video_finder_horizontalLayout.addLayout(status_muxing_verticalLayout)

        vertical_splitter.addWidget(self.video_finder_widget)

        download_table_content_widget_verticalLayout.addWidget(vertical_splitter)

        download_table_horizontalLayout.addWidget(horizontal_splitter)

        self.frame.setLayout(download_table_horizontalLayout)

        self.verticalLayout.addWidget(self.frame)

        self.setCentralWidget(self.centralwidget)

        # menubar
        self.menubar = QMenuBar(self)
        self.menubar.setGeometry(QRect(0, 0, 600, 24))
        self.setMenuBar(self.menubar)
        self.fileMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", '&File'))
        self.editMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", '&Edit'))
        self.viewMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", '&View'))
        self.downloadMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", '&Download'))
        self.queueMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", '&Queue'))
        self.videoFinderMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'V&ideo Finder'))
        self.helpMenu = self.menubar.addMenu(QCoreApplication.translate("mainwindow_ui_tr", '&Help'))

        # self.viewMenu submenus
        self.sortMenu = self.viewMenu.addMenu(QCoreApplication.translate("mainwindow_ui_tr", 'Sort by'))

        # statusbar
        self.statusbar = QStatusBar(self)
        self.setStatusBar(self.statusbar)
        self.statusbar.showMessage(QCoreApplication.translate("mainwindow_ui_tr", "Persepolis Download Manager"))

        # toolBar
        self.toolBar2 = QToolBar(self)
        self.addToolBar(Qt.TopToolBarArea, self.toolBar2)
#         self.toolBar2.setWindowTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Menu'))
        self.toolBar2.setFloatable(False)
        self.toolBar2.setMovable(False)

        self.toolBar = QToolBar(self)
        self.addToolBar(Qt.TopToolBarArea, self.toolBar)
#         self.toolBar.setWindowTitle(QCoreApplication.translate("mainwindow_ui_tr", 'Toolbar'))
        self.toolBar.setFloatable(False)
        self.toolBar.setMovable(False)

        # toolBar and menubar and actions
        self.persepolis_setting.beginGroup('settings/shortcuts')

        # videoFinderAddLinkAction
        self.videoFinderAddLinkAction = QAction(QIcon(icons + 'video_finder'), QCoreApplication.translate("mainwindow_ui_tr", 'Find Video Links...'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Download video or audio from Youtube, Vimeo, etc.'),
                                                triggered=self.showVideoFinderAddLinkWindow)

        self.videoFinderAddLinkAction_shortcut = QShortcut(self.persepolis_setting.value(
            'video_finder_shortcut'), self, self.showVideoFinderAddLinkWindow)

        self.videoFinderMenu.addAction(self.videoFinderAddLinkAction)

        # stopAllAction
        self.stopAllAction = QAction(QIcon(icons + 'stop_all'), QCoreApplication.translate("mainwindow_ui_tr", 'Stop All Active Downloads'),
                                     self, statusTip='Stop All Active Downloads', triggered=self.stopAllDownloads)
        self.downloadMenu.addAction(self.stopAllAction)

        # sort_file_name_Action
        self.sort_file_name_Action = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'File Name'), self, triggered=self.sortByName)
        self.sortMenu.addAction(self.sort_file_name_Action)

        # sort_file_size_Action
        self.sort_file_size_Action = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'File Size'), self, triggered=self.sortBySize)
        self.sortMenu.addAction(self.sort_file_size_Action)

        # sort_first_try_date_Action
        self.sort_first_try_date_Action = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'First Try Date'), self, triggered=self.sortByFirstTry)
        self.sortMenu.addAction(self.sort_first_try_date_Action)

        # sort_last_try_date_Action
        self.sort_last_try_date_Action = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'Last Try Date'), self, triggered=self.sortByLastTry)
        self.sortMenu.addAction(self.sort_last_try_date_Action)

        # sort_download_status_Action
        self.sort_download_status_Action = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'Download Status'), self, triggered=self.sortByStatus)
        self.sortMenu.addAction(self.sort_download_status_Action)

        # trayAction
        self.trayAction = QAction(QCoreApplication.translate("mainwindow_ui_tr", 'Show System Tray Icon'), self,
                                  statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Show/Hide system tray icon"), triggered=self.showTray)
        self.trayAction.setCheckable(True)
        self.viewMenu.addAction(self.trayAction)

        # showMenuBarAction
        self.showMenuBarAction = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'Show Menubar'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Show Menubar'), triggered=self.showMenuBar)
        self.showMenuBarAction.setCheckable(True)
        self.viewMenu.addAction(self.showMenuBarAction)

        # showSidePanelAction
        self.showSidePanelAction = QAction(
            QCoreApplication.translate("mainwindow_ui_tr", 'Show Side Panel'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Show Side Panel'), triggered=self.showSidePanel)
        self.showSidePanelAction.setCheckable(True)
        self.viewMenu.addAction(self.showSidePanelAction)

        # minimizeAction
        self.minimizeAction = QAction(QIcon(icons + 'minimize'), QCoreApplication.translate("mainwindow_ui_tr", 'Minimize to System Tray'), self,
                                      statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Minimize to System Tray"), triggered=self.minMaxTray)

        self.minimizeAction_shortcut = QShortcut(
            self.persepolis_setting.value('hide_window_shortcut'), self, self.minMaxTray)
        self.viewMenu.addAction(self.minimizeAction)

        # addlinkAction
        self.addlinkAction = QAction(QIcon(icons + 'add'), QCoreApplication.translate("mainwindow_ui_tr", 'Add New Download Link...'), self,
                                     statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Add New Download Link"), triggered=self.addLinkButtonPressed)

        self.addlinkAction_shortcut = QShortcut(self.persepolis_setting.value(
            'add_new_download_shortcut'), self, self.addLinkButtonPressed)
        self.fileMenu.addAction(self.addlinkAction)

        # importText
        self.addtextfileAction = QAction(QIcon(icons + 'file'), QCoreApplication.translate("mainwindow_ui_tr", 'Import Links from Text File...'), self,
                                         statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Create a text file and put links in it, line by line!'), triggered=self.importText)

        self.addtextfileAction_shortcut = QShortcut(
            self.persepolis_setting.value('import_text_shortcut'), self, self.importText)

        self.fileMenu.addAction(self.addtextfileAction)

        # importText From Clipboard
        self.addFromClipboardAction = QAction(QIcon(icons + 'clipboard'), QCoreApplication.translate("mainwindow_ui_tr", 'Import Links from Clipboard...'), self,
                                              statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Import Links From Clipboard'), triggered=self.importLinksFromClipboard)

        self.fileMenu.addAction(self.addFromClipboardAction)

        # resumeAction
        self.resumeAction = QAction(QIcon(icons + 'play'), QCoreApplication.translate("mainwindow_ui_tr", 'Resume Download'), self,
                                    statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Resume Download"), triggered=self.resumeButtonPressed)

        self.downloadMenu.addAction(self.resumeAction)

        # pauseAction
        self.pauseAction = QAction(QIcon(icons + 'pause'), QCoreApplication.translate("mainwindow_ui_tr", 'Pause Download'), self,
                                   statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Pause Download"), triggered=self.pauseButtonPressed)

        self.downloadMenu.addAction(self.pauseAction)

        # stopAction
        self.stopAction = QAction(QIcon(icons + 'stop'), QCoreApplication.translate("mainwindow_ui_tr", 'Stop Download'), self,
                                  statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Stop/Cancel Download"), triggered=self.stopButtonPressed)

        self.downloadMenu.addAction(self.stopAction)

        # propertiesAction
        self.propertiesAction = QAction(QIcon(icons + 'setting'), QCoreApplication.translate("mainwindow_ui_tr", 'Properties'), self,
                                        statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Properties"), triggered=self.propertiesButtonPressed)

        self.downloadMenu.addAction(self.propertiesAction)

        # progressAction
        self.progressAction = QAction(QIcon(icons + 'window'), QCoreApplication.translate("mainwindow_ui_tr", 'Progress'), self,
                                      statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Progress"), triggered=self.progressButtonPressed)

        self.downloadMenu.addAction(self.progressAction)

        # openFileAction
        self.openFileAction = QAction(QIcon(
            icons + 'file'), QCoreApplication.translate("mainwindow_ui_tr", 'Open File...'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Open File...'), triggered=self.openFile)
        self.fileMenu.addAction(self.openFileAction)

        # openDownloadFolderAction
        self.openDownloadFolderAction = QAction(QIcon(
            icons + 'folder'), QCoreApplication.translate("mainwindow_ui_tr", 'Open Download Folder'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Open Download Folder'), triggered=self.openDownloadFolder)

        self.fileMenu.addAction(self.openDownloadFolderAction)

        # openDefaultDownloadFolderAction
        self.openDefaultDownloadFolderAction = QAction(QIcon(
            icons + 'folder'), QCoreApplication.translate("mainwindow_ui_tr", 'Open Default Download Folder'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Open Default Download Folder'), triggered=self.openDefaultDownloadFolder)

        self.fileMenu.addAction(self.openDefaultDownloadFolderAction)

        # exitAction
        self.exitAction = QAction(QIcon(icons + 'exit'), QCoreApplication.translate("mainwindow_ui_tr", 'Exit'), self,
                                  statusTip=QCoreApplication.translate("mainwindow_ui_tr", "Exit"), triggered=self.closeAction)

        self.exitAction_shortcut = QShortcut(self.persepolis_setting.value('quit_shortcut'), self, self.closeAction)

        self.fileMenu.addAction(self.exitAction)

        # clearAction
        self.clearAction = QAction(QIcon(icons + 'multi_remove'), QCoreApplication.translate("mainwindow_ui_tr", 'Clear Download List'),
                                   self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Clear all items in download list'), triggered=self.clearDownloadList)
        self.editMenu.addAction(self.clearAction)

        # removeSelectedAction
        self.removeSelectedAction = QAction(QIcon(icons + 'remove'), QCoreApplication.translate("mainwindow_ui_tr", 'Remove Selected Downloads from List'),
                                            self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Remove Selected Downloads from List'), triggered=self.removeSelected)

        self.removeSelectedAction_shortcut = QShortcut(
            self.persepolis_setting.value('remove_shortcut'), self, self.removeSelected)

        self.editMenu.addAction(self.removeSelectedAction)
        self.removeSelectedAction.setEnabled(False)

        # deleteSelectedAction
        self.deleteSelectedAction = QAction(QIcon(icons + 'trash'), QCoreApplication.translate("mainwindow_ui_tr", 'Delete Selected Download Files'),
                                            self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Delete Selected Download Files'), triggered=self.deleteSelected)

        self.deleteSelectedAction_shortcut = QShortcut(
            self.persepolis_setting.value('delete_shortcut'), self, self.deleteSelected)

        self.editMenu.addAction(self.deleteSelectedAction)
        self.deleteSelectedAction.setEnabled(False)

        # moveSelectedDownloadsAction
        self.moveSelectedDownloadsAction = QAction(QIcon(icons + 'folder'), QCoreApplication.translate("mainwindow_ui_tr", 'Move Selected Download Files to Another Folder...'),
                                                   self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Move Selected Download Files to Another Folder'), triggered=self.moveSelectedDownloads)

        self.editMenu.addAction(self.moveSelectedDownloadsAction)
        self.moveSelectedDownloadsAction.setEnabled(False)

        # createQueueAction
        self.createQueueAction = QAction(QIcon(icons + 'add_queue'), QCoreApplication.translate("mainwindow_ui_tr", 'Create New Queue...'),
                                         self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Create new download queue'), triggered=self.createQueue)
        self.queueMenu.addAction(self.createQueueAction)

        # removeQueueAction
        self.removeQueueAction = QAction(QIcon(icons + 'remove_queue'), QCoreApplication.translate("mainwindow_ui_tr", 'Remove Queue'),
                                         self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Remove this queue'), triggered=self.removeQueue)
        self.queueMenu.addAction(self.removeQueueAction)

        # startQueueAction
        self.startQueueAction = QAction(QIcon(
            icons + 'start_queue'), QCoreApplication.translate("mainwindow_ui_tr", 'Start this queue'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Start Queue'), triggered=self.startQueue)

        self.queueMenu.addAction(self.startQueueAction)

        # stopQueueAction
        self.stopQueueAction = QAction(QIcon(
            icons + 'stop_queue'), QCoreApplication.translate("mainwindow_ui_tr", 'Stop this queue'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Stop Queue'), triggered=self.stopQueue)

        self.queueMenu.addAction(self.stopQueueAction)

        # moveUpSelectedAction
        self.moveUpSelectedAction = QAction(QIcon(icons + 'multi_up'), QCoreApplication.translate("mainwindow_ui_tr", 'Move Selected Items Up'), self,
                                            statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Move currently selected items up by one row'), triggered=self.moveUpSelected)

        self.moveUpSelectedAction_shortcut = QShortcut(self.persepolis_setting.value(
            'move_up_selection_shortcut'), self, self.moveUpSelected)

        self.queueMenu.addAction(self.moveUpSelectedAction)

        # moveDownSelectedAction
        self.moveDownSelectedAction = QAction(QIcon(icons + 'multi_down'), QCoreApplication.translate("mainwindow_ui_tr", 'Move Selected Items Down'),
                                              self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Move currently selected items down by one row'), triggered=self.moveDownSelected)
        self.moveDownSelectedAction_shortcut = QShortcut(self.persepolis_setting.value(
            'move_down_selection_shortcut'), self, self.moveDownSelected)

        self.queueMenu.addAction(self.moveDownSelectedAction)

        # preferencesAction
        self.preferencesAction = QAction(QIcon(icons + 'preferences'), QCoreApplication.translate("mainwindow_ui_tr", 'Preferences'),
                                         self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Preferences'), triggered=self.openPreferences, menuRole=QAction.MenuRole.PreferencesRole)
        self.editMenu.addAction(self.preferencesAction)

        # aboutAction
        self.aboutAction = QAction(QIcon(
            icons + 'about'), QCoreApplication.translate("mainwindow_ui_tr", 'About'), self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'About'), triggered=self.openAbout, menuRole=QAction.MenuRole.AboutRole)
        self.helpMenu.addAction(self.aboutAction)

        # issueAction
        self.issueAction = QAction(QIcon(icons + 'about'), QCoreApplication.translate("mainwindow_ui_tr", 'Report an Issue'),
                                   self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Report an issue'), triggered=self.reportIssue)
        self.helpMenu.addAction(self.issueAction)

        # logAction
        self.logAction = QAction(QIcon(icons + 'about'), QCoreApplication.translate("mainwindow_ui_tr", 'Show Log File'),
                                 self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Help'), triggered=self.showLog)
        self.helpMenu.addAction(self.logAction)

        # helpAction
        self.helpAction = QAction(QIcon(icons + 'about'), QCoreApplication.translate("mainwindow_ui_tr", 'Help'),
                                  self, statusTip=QCoreApplication.translate("mainwindow_ui_tr", 'Help'), triggered=self.persepolisHelp)
        self.helpMenu.addAction(self.helpAction)

        self.persepolis_setting.endGroup()

        self.qmenu = MenuWidget(self)

        self.toolBar2.addWidget(self.qmenu)

        # labels
        self.queue_panel_show_button.setText(QCoreApplication.translate("mainwindow_ui_tr", "Hide Options"))
        self.start_checkBox.setText(QCoreApplication.translate("mainwindow_ui_tr", "Start Time"))

        self.end_checkBox.setText(QCoreApplication.translate("mainwindow_ui_tr", "End Time"))

        self.reverse_checkBox.setText(QCoreApplication.translate(
            "mainwindow_ui_tr", "Download bottom of\n the list first"))

        self.after_checkBox.setText(QCoreApplication.translate("mainwindow_ui_tr", "After download"))
        self.after_comboBox.setItemText(0, QCoreApplication.translate("mainwindow_ui_tr", "Shut Down"))

        self.keep_awake_checkBox.setText(QCoreApplication.translate("mainwindow_ui_tr", "Keep System Awake!"))
        self.keep_awake_checkBox.setToolTip(
            QCoreApplication.translate("mainwindow_ui_tr", "<html><head/><body><p>This option will prevent the system from going to sleep.\n            It is necessary if your power manager is suspending the system automatically. </p></body></html>"))

        self.after_pushButton.setText(QCoreApplication.translate("mainwindow_ui_tr", "Apply"))

        self.muxing_pushButton.setText(QCoreApplication.translate("mainwindow_ui_tr", "Start Mixing"))

        self.video_label.setText(QCoreApplication.translate("mainwindow_ui_tr", "<b>Video File Status: </b>"))
        self.audio_label.setText(QCoreApplication.translate("mainwindow_ui_tr", "<b>Audio File Status: </b>"))

        self.video_finder_status_label.setText(QCoreApplication.translate("mainwindow_ui_tr", "<b>Status: </b>"))
        self.muxing_status_label.setText(QCoreApplication.translate("mainwindow_ui_tr", "<b>Mixing status: </b>"))

    def retranslateUi(self):
        """Re-apply every visible string. Called when the application locale changes."""
        tr = QCoreApplication.translate

        self.setWindowTitle(tr("mainwindow_ui_tr", "Persepolis Download Manager"))

        self.category_tree_model.setHorizontalHeaderLabels(
            [tr("mainwindow_ui_tr", 'Category')])

        self.download_table.setHorizontalHeaderLabels([
            tr("mainwindow_ui_tr", 'File Name'),
            tr("mainwindow_ui_tr", 'Status'),
            tr("mainwindow_ui_tr", 'Size'),
            tr("mainwindow_ui_tr", 'Downloaded'),
            tr("mainwindow_ui_tr", 'Percentage'),
            tr("mainwindow_ui_tr", 'Connections'),
            tr("mainwindow_ui_tr", 'Transfer Rate'),
            tr("mainwindow_ui_tr", 'Estimated Time Left'),
            'Gid',
            tr("mainwindow_ui_tr", 'Link'),
            tr("mainwindow_ui_tr", 'First Try Date'),
            tr("mainwindow_ui_tr", 'Last Try Date'),
            tr("mainwindow_ui_tr", 'Category')])

        self.fileMenu.setTitle(tr("mainwindow_ui_tr", '&File'))
        self.editMenu.setTitle(tr("mainwindow_ui_tr", '&Edit'))
        self.viewMenu.setTitle(tr("mainwindow_ui_tr", '&View'))
        self.downloadMenu.setTitle(tr("mainwindow_ui_tr", '&Download'))
        self.queueMenu.setTitle(tr("mainwindow_ui_tr", '&Queue'))
        self.videoFinderMenu.setTitle(tr("mainwindow_ui_tr", 'V&ideo Finder'))
        self.helpMenu.setTitle(tr("mainwindow_ui_tr", '&Help'))
        self.sortMenu.setTitle(tr("mainwindow_ui_tr", 'Sort by'))

        self.statusbar.showMessage(tr("mainwindow_ui_tr", "Persepolis Download Manager"))

        self.videoFinderAddLinkAction.setText(tr("mainwindow_ui_tr", 'Find Video Links...'))
        self.videoFinderAddLinkAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Download video or audio from Youtube, Vimeo, etc.'))
        self.stopAllAction.setText(tr("mainwindow_ui_tr", 'Stop All Active Downloads'))
        self.stopAllAction.setStatusTip(tr("mainwindow_ui_tr", 'Stop All Active Downloads'))
        self.sort_file_name_Action.setText(tr("mainwindow_ui_tr", 'File Name'))
        self.sort_file_size_Action.setText(tr("mainwindow_ui_tr", 'File Size'))
        self.sort_first_try_date_Action.setText(tr("mainwindow_ui_tr", 'First Try Date'))
        self.sort_last_try_date_Action.setText(tr("mainwindow_ui_tr", 'Last Try Date'))
        self.sort_download_status_Action.setText(tr("mainwindow_ui_tr", 'Download Status'))
        self.trayAction.setText(tr("mainwindow_ui_tr", 'Show System Tray Icon'))
        self.trayAction.setStatusTip(tr("mainwindow_ui_tr", "Show/Hide system tray icon"))
        self.showMenuBarAction.setText(tr("mainwindow_ui_tr", 'Show Menubar'))
        self.showMenuBarAction.setStatusTip(tr("mainwindow_ui_tr", 'Show Menubar'))
        self.showSidePanelAction.setText(tr("mainwindow_ui_tr", 'Show Side Panel'))
        self.showSidePanelAction.setStatusTip(tr("mainwindow_ui_tr", 'Show Side Panel'))

        # keep the minimize action consistent with the window's current state
        if self.isVisible():
            self.minimizeAction.setText(
                tr("mainwindow_src_ui_tr", 'Minimize to system tray'))
        else:
            self.minimizeAction.setText(
                tr("mainwindow_src_ui_tr", 'Show main Window'))

        self.addlinkAction.setText(tr("mainwindow_ui_tr", 'Add New Download Link...'))
        self.addlinkAction.setStatusTip(tr("mainwindow_ui_tr", "Add New Download Link"))
        self.addtextfileAction.setText(tr("mainwindow_ui_tr", 'Import Links from Text File...'))
        self.addtextfileAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Create a text file and put links in it, line by line!'))
        self.addFromClipboardAction.setText(tr("mainwindow_ui_tr", 'Import Links from Clipboard...'))
        self.addFromClipboardAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Import Links From Clipboard'))
        self.resumeAction.setText(tr("mainwindow_ui_tr", 'Resume Download'))
        self.resumeAction.setStatusTip(tr("mainwindow_ui_tr", "Resume Download"))
        self.pauseAction.setText(tr("mainwindow_ui_tr", 'Pause Download'))
        self.pauseAction.setStatusTip(tr("mainwindow_ui_tr", "Pause Download"))
        self.stopAction.setText(tr("mainwindow_ui_tr", 'Stop Download'))
        self.stopAction.setStatusTip(tr("mainwindow_ui_tr", "Stop/Cancel Download"))
        self.propertiesAction.setText(tr("mainwindow_ui_tr", 'Properties'))
        self.propertiesAction.setStatusTip(tr("mainwindow_ui_tr", "Properties"))
        self.progressAction.setText(tr("mainwindow_ui_tr", 'Progress'))
        self.progressAction.setStatusTip(tr("mainwindow_ui_tr", "Progress"))
        self.openFileAction.setText(tr("mainwindow_ui_tr", 'Open File...'))
        self.openFileAction.setStatusTip(tr("mainwindow_ui_tr", 'Open File...'))
        self.openDownloadFolderAction.setText(tr("mainwindow_ui_tr", 'Open Download Folder'))
        self.openDownloadFolderAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Open Download Folder'))
        self.openDefaultDownloadFolderAction.setText(
            tr("mainwindow_ui_tr", 'Open Default Download Folder'))
        self.openDefaultDownloadFolderAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Open Default Download Folder'))
        self.exitAction.setText(tr("mainwindow_ui_tr", 'Exit'))
        self.exitAction.setStatusTip(tr("mainwindow_ui_tr", "Exit"))
        self.clearAction.setText(tr("mainwindow_ui_tr", 'Clear Download List'))
        self.clearAction.setStatusTip(tr("mainwindow_ui_tr", 'Clear all items in download list'))
        self.removeSelectedAction.setText(
            tr("mainwindow_ui_tr", 'Remove Selected Downloads from List'))
        self.removeSelectedAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Remove Selected Downloads from List'))
        self.deleteSelectedAction.setText(
            tr("mainwindow_ui_tr", 'Delete Selected Download Files'))
        self.deleteSelectedAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Delete Selected Download Files'))
        self.moveSelectedDownloadsAction.setText(
            tr("mainwindow_ui_tr", 'Move Selected Download Files to Another Folder...'))
        self.moveSelectedDownloadsAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Move Selected Download Files to Another Folder'))
        self.createQueueAction.setText(tr("mainwindow_ui_tr", 'Create New Queue...'))
        self.createQueueAction.setStatusTip(tr("mainwindow_ui_tr", 'Create new download queue'))
        self.removeQueueAction.setText(tr("mainwindow_ui_tr", 'Remove Queue'))
        self.removeQueueAction.setStatusTip(tr("mainwindow_ui_tr", 'Remove this queue'))
        self.startQueueAction.setText(tr("mainwindow_ui_tr", 'Start this queue'))
        self.startQueueAction.setStatusTip(tr("mainwindow_ui_tr", 'Start Queue'))
        self.stopQueueAction.setText(tr("mainwindow_ui_tr", 'Stop this queue'))
        self.stopQueueAction.setStatusTip(tr("mainwindow_ui_tr", 'Stop Queue'))
        self.moveUpSelectedAction.setText(tr("mainwindow_ui_tr", 'Move Selected Items Up'))
        self.moveUpSelectedAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Move currently selected items up by one row'))
        self.moveDownSelectedAction.setText(
            tr("mainwindow_ui_tr", 'Move Selected Items Down'))
        self.moveDownSelectedAction.setStatusTip(
            tr("mainwindow_ui_tr", 'Move currently selected items down by one row'))
        self.preferencesAction.setText(tr("mainwindow_ui_tr", 'Preferences'))
        self.preferencesAction.setStatusTip(tr("mainwindow_ui_tr", 'Preferences'))
        self.aboutAction.setText(tr("mainwindow_ui_tr", 'About'))
        self.aboutAction.setStatusTip(tr("mainwindow_ui_tr", 'About'))
        self.issueAction.setText(tr("mainwindow_ui_tr", 'Report an Issue'))
        self.issueAction.setStatusTip(tr("mainwindow_ui_tr", 'Report an issue'))
        self.logAction.setText(tr("mainwindow_ui_tr", 'Show Log File'))
        self.logAction.setStatusTip(tr("mainwindow_ui_tr", 'Help'))
        self.helpAction.setText(tr("mainwindow_ui_tr", 'Help'))
        self.helpAction.setStatusTip(tr("mainwindow_ui_tr", 'Help'))

        self.queue_panel_show_button.setText(tr("mainwindow_ui_tr", "Hide Options"))
        self.start_checkBox.setText(tr("mainwindow_ui_tr", "Start Time"))
        self.end_checkBox.setText(tr("mainwindow_ui_tr", "End Time"))
        self.reverse_checkBox.setText(
            tr("mainwindow_ui_tr", "Download bottom of\n the list first"))
        self.after_checkBox.setText(tr("mainwindow_ui_tr", "After download"))
        self.after_comboBox.setItemText(0, tr("mainwindow_ui_tr", "Shut Down"))
        self.keep_awake_checkBox.setText(tr("mainwindow_ui_tr", "Keep System Awake!"))
        self.keep_awake_checkBox.setToolTip(
            tr("mainwindow_ui_tr", "<html><head/><body><p>This option will prevent the system from going to sleep.\n            It is necessary if your power manager is suspending the system automatically. </p></body></html>"))
        self.after_pushButton.setText(tr("mainwindow_ui_tr", "Apply"))
        self.muxing_pushButton.setText(tr("mainwindow_ui_tr", "Start Mixing"))
        self.video_label.setText(tr("mainwindow_ui_tr", "<b>Video File Status: </b>"))
        self.audio_label.setText(tr("mainwindow_ui_tr", "<b>Audio File Status: </b>"))
        self.video_finder_status_label.setText(tr("mainwindow_ui_tr", "<b>Status: </b>"))
        self.muxing_status_label.setText(tr("mainwindow_ui_tr", "<b>Mixing status: </b>"))

    def changeEvent(self, event):
        if event.type() == QEvent.LanguageChange:
            self.retranslateUi()
        super().changeEvent(event)
