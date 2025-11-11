from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QComboBox, QRadioButton


class ColorDimList(QComboBox):
    channelChanged = pyqtSignal(object)

    def __init__(self):
        super().__init__()
        self.active_dim = 'RGB'
        self._selected_channel = 'Все'

    def init_list(self):
        self.addItem("RGB")
        self.addItem("HSL")
        self.addItem("HSV")
        self.addItem("YCbCr.601")
        self.addItem("YCbCr.709")
        self.addItem("YCoCg")
        self.addItem("CMY")

    def change_channels_layout(self, channel_name, layout):
        self.clear_channels_layout(layout)
        self.set_checkboxes_by_color_dim_name(channel_name, layout)

    def set_checkboxes_by_color_dim_name(self, name, layout):
        if name in ['RGB', 'HSL', 'HSV', 'CMY']:
            for c in name:
                radioBtn = QRadioButton(c)
                radioBtn.channel = c
                radioBtn.toggled.connect(self.onClicked)
                layout.addWidget(radioBtn)

        radioBtn = QRadioButton('Все')
        radioBtn.setChecked(True)

        layout.addWidget(radioBtn)

    def clear_channels_layout(self, layout):
        index = layout.count() - 1
        if index == 0:
            return
        while index >= 0:
            widget = layout.itemAt(index).widget()
            widget.setParent(None)
            index -= 1

    def onClicked(self):
        radioButton = self.sender()
        self.selected_channel = radioButton.channel

    # нужно для уведомления класса TopButtons об изменении переменной
    @property
    def selected_channel(self):
        return self._selected_channel

    @selected_channel.setter
    def selected_channel(self, value):
        self._selected_channel = value
        self.channelChanged.emit(value)
