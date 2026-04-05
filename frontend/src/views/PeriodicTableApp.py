#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
元素周期表桌面应用 - 精美UI设计
Author: Claude
"""

import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QGridLayout, QLabel, QPushButton, QStackedWidget, QMessageBox,
                             QFrame, QProgressBar, QLCDNumber, QGroupBox, QDialog, QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QObject, QPropertyAnimation, QRect
from PyQt5.QtGui import QFont, QColor, QPalette, QPainter, QBrush, QPen, QIcon, QPixmap, QLinearGradient, QPainterPath

# ============ 元素周期表数据 ============
ELEMENTS = [
    {"number": 1, "symbol": "H", "name": "氢", "mass": 1.008, "category": "非金属", "color": "#4CAF50"},
    {"number": 2, "symbol": "He", "name": "氦", "mass": 4.003, "category": "稀有气体", "color": "#9C27B0"},
    {"number": 3, "symbol": "Li", "name": "锂", "mass": 6.941, "category": "碱金属", "color": "#F44336"},
    {"number": 4, "symbol": "Be", "name": "铍", "mass": 9.012, "category": "碱土金属", "color": "#FF9800"},
    {"number": 5, "symbol": "B", "name": "硼", "mass": 10.81, "category": "类金属", "color": "#00BCD4"},
    {"number": 6, "symbol": "C", "name": "碳", "mass": 12.01, "category": "非金属", "color": "#4CAF50"},
    {"number": 7, "symbol": "N", "name": "氮", "mass": 14.01, "category": "非金属", "color": "#4CAF50"},
    {"number": 8, "symbol": "O", "name": "氧", "mass": 16.00, "category": "非金属", "color": "#4CAF50"},
    {"number": 9, "symbol": "F", "name": "氟", "mass": 19.00, "category": "卤素", "color": "#03A9F4"},
    {"number": 10, "symbol": "Ne", "name": "氖", "mass": 20.18, "category": "稀有气体", "color": "#9C27B0"},
    {"number": 11, "symbol": "Na", "name": "钠", "mass": 22.99, "category": "碱金属", "color": "#F44336"},
    {"number": 12, "symbol": "Mg", "name": "镁", "mass": 24.31, "category": "碱土金属", "color": "#FF9800"},
    {"number": 13, "symbol": "Al", "name": "铝", "mass": 26.98, "category": "贫金属", "color": "#607D8B"},
    {"number": 14, "symbol": "Si", "name": "硅", "mass": 28.09, "category": "类金属", "color": "#00BCD4"},
    {"number": 15, "symbol": "P", "name": "磷", "mass": 30.97, "category": "非金属", "color": "#4CAF50"},
    {"number": 16, "symbol": "S", "name": "硫", "mass": 32.07, "category": "非金属", "color": "#4CAF50"},
    {"number": 17, "symbol": "Cl", "name": "氯", "mass": 35.45, "category": "卤素", "color": "#03A9F4"},
    {"number": 18, "symbol": "Ar", "name": "氩", "mass": 39.95, "category": "稀有气体", "color": "#9C27B0"},
    {"number": 19, "symbol": "K", "name": "钾", "mass": 39.10, "category": "碱金属", "color": "#F44336"},
    {"number": 20, "symbol": "Ca", "name": "钙", "mass": 40.08, "category": "碱土金属", "color": "#FF9800"},
    {"number": 21, "symbol": "Sc", "name": "钪", "mass": 44.96, "category": "过渡金属", "color": "#795548"},
    {"number": 22, "symbol": "Ti", "name": "钛", "mass": 47.87, "category": "过渡金属", "color": "#795548"},
    {"number": 23, "symbol": "V", "name": "钒", "mass": 50.94, "category": "过渡金属", "color": "#795548"},
    {"number": 24, "symbol": "Cr", "name": "铬", "mass": 52.00, "category": "过渡金属", "color": "#795548"},
    {"number": 25, "symbol": "Mn", "name": "锰", "mass": 54.94, "category": "过渡金属", "color": "#795548"},
    {"number": 26, "symbol": "Fe", "name": "铁", "mass": 55.85, "category": "过渡金属", "color": "#795548"},
    {"number": 27, "symbol": "Co", "name": "钴", "mass": 58.93, "category": "过渡金属", "color": "#795548"},
    {"number": 28, "symbol": "Ni", "name": "镍", "mass": 58.69, "category": "过渡金属", "color": "#795548"},
    {"number": 29, "symbol": "Cu", "name": "铜", "mass": 63.55, "category": "过渡金属", "color": "#E91E63"},
    {"number": 30, "symbol": "Zn", "name": "锌", "mass": 65.38, "category": "过渡金属", "color": "#795548"},
    {"number": 31, "symbol": "Ga", "name": "镓", "mass": 69.72, "category": "贫金属", "color": "#607D8B"},
    {"number": 32, "symbol": "Ge", "name": "锗", "mass": 72.63, "category": "类金属", "color": "#00BCD4"},
    {"number": 33, "symbol": "As", "name": "砷", "mass": 74.92, "category": "类金属", "color": "#00BCD4"},
    {"number": 34, "symbol": "Se", "name": "硒", "mass": 78.97, "category": "非金属", "color": "#4CAF50"},
    {"number": 35, "symbol": "Br", "name": "溴", "mass": 79.90, "category": "卤素", "color": "#03A9F4"},
    {"number": 36, "symbol": "Kr", "name": "氪", "mass": 83.80, "category": "稀有气体", "color": "#9C27B0"},
    {"number": 37, "symbol": "Rb", "name": "铷", "mass": 85.47, "category": "碱金属", "color": "#F44336"},
    {"number": 38, "symbol": "Sr", "name": "锶", "mass": 87.62, "category": "碱土金属", "color": "#FF9800"},
    {"number": 39, "symbol": "Y", "name": "钇", "mass": 88.91, "category": "过渡金属", "color": "#795548"},
    {"number": 40, "symbol": "Zr", "name": "锆", "mass": 91.22, "category": "过渡金属", "color": "#795548"},
    {"number": 41, "symbol": "Nb", "name": "铌", "mass": 92.91, "category": "过渡金属", "color": "#795548"},
    {"number": 42, "symbol": "Mo", "name": "钼", "mass": 95.95, "category": "过渡金属", "color": "#795548"},
    {"number": 43, "symbol": "Tc", "name": "锝", "mass": 98.00, "category": "过渡金属", "color": "#795548"},
    {"number": 44, "symbol": "Ru", "name": "钌", "mass": 101.1, "category": "过渡金属", "color": "#795548"},
    {"number": 45, "symbol": "Rh", "name": "铑", "mass": 102.9, "category": "过渡金属", "color": "#795548"},
    {"number": 46, "symbol": "Pd", "name": "钯", "mass": 106.4, "category": "过渡金属", "color": "#795548"},
    {"number": 47, "symbol": "Ag", "name": "银", "mass": 107.9, "category": "过渡金属", "color": "#C0C0C0"},
    {"number": 48, "symbol": "Cd", "name": "镉", "mass": 112.4, "category": "过渡金属", "color": "#795548"},
    {"number": 49, "symbol": "In", "name": "铟", "mass": 114.8, "category": "贫金属", "color": "#607D8B"},
    {"number": 50, "symbol": "Sn", "name": "锡", "mass": 118.7, "category": "贫金属", "color": "#607D8B"},
    {"number": 51, "symbol": "Sb", "name": "锑", "mass": 121.8, "category": "类金属", "color": "#00BCD4"},
    {"number": 52, "symbol": "Te", "name": "碲", "mass": 127.6, "category": "类金属", "color": "#00BCD4"},
    {"number": 53, "symbol": "I", "name": "碘", "mass": 126.9, "category": "卤素", "color": "#03A9F4"},
    {"number": 54, "symbol": "Xe", "name": "氙", "mass": 131.3, "category": "稀有气体", "color": "#9C27B0"},
    {"number": 55, "symbol": "Cs", "name": "铯", "mass": 132.9, "category": "碱金属", "color": "#F44336"},
    {"number": 56, "symbol": "Ba", "name": "钡", "mass": 137.3, "category": "碱土金属", "color": "#FF9800"},
    {"number": 57, "symbol": "La", "name": "镧", "mass": 138.9, "category": "镧系", "color": "#8BC34A"},
    {"number": 58, "symbol": "Ce", "name": "铈", "mass": 140.1, "category": "镧系", "color": "#8BC34A"},
    {"number": 59, "symbol": "Pr", "name": "镨", "mass": 140.9, "category": "镧系", "color": "#8BC34A"},
    {"number": 60, "symbol": "Nd", "name": "钕", "mass": 144.2, "category": "镧系", "color": "#8BC34A"},
    {"number": 61, "symbol": "Pm", "name": "钷", "mass": 145.0, "category": "镧系", "color": "#8BC34A"},
    {"number": 62, "symbol": "Sm", "name": "钐", "mass": 150.4, "category": "镧系", "color": "#8BC34A"},
    {"number": 63, "symbol": "Eu", "name": "铕", "mass": 152.0, "category": "镧系", "color": "#8BC34A"},
    {"number": 64, "symbol": "Gd", "name": "钆", "mass": 157.3, "category": "镧系", "color": "#8BC34A"},
    {"number": 65, "symbol": "Tb", "name": "铽", "mass": 158.9, "category": "镧系", "color": "#8BC34A"},
    {"number": 66, "symbol": "Dy", "name": "镝", "mass": 162.5, "category": "镧系", "color": "#8BC34A"},
    {"number": 67, "symbol": "Ho", "name": "钬", "mass": 164.9, "category": "镧系", "color": "#8BC34A"},
    {"number": 68, "symbol": "Er", "name": "铒", "mass": 167.3, "category": "镧系", "color": "#8BC34A"},
    {"number": 69, "symbol": "Tm", "name": "铥", "mass": 168.9, "category": "镧系", "color": "#8BC34A"},
    {"number": 70, "symbol": "Yb", "name": "镱", "mass": 173.0, "category": "镧系", "color": "#8BC34A"},
    {"number": 71, "symbol": "Lu", "name": "镥", "mass": 175.0, "category": "镧系", "color": "#8BC34A"},
    {"number": 72, "symbol": "Hf", "name": "铪", "mass": 178.5, "category": "过渡金属", "color": "#795548"},
    {"number": 73, "symbol": "Ta", "name": "钽", "mass": 180.9, "category": "过渡金属", "color": "#795548"},
    {"number": 74, "symbol": "W", "name": "钨", "mass": 183.8, "category": "过渡金属", "color": "#795548"},
    {"number": 75, "symbol": "Re", "name": "铼", "mass": 186.2, "category": "过渡金属", "color": "#795548"},
    {"number": 76, "symbol": "Os", "name": "锇", "mass": 190.2, "category": "过渡金属", "color": "#795548"},
    {"number": 77, "symbol": "Ir", "name": "铱", "mass": 192.2, "category": "过渡金属", "color": "#795548"},
    {"number": 78, "symbol": "Pt", "name": "铂", "mass": 195.1, "category": "过渡金属", "color": "#795548"},
    {"number": 79, "symbol": "Au", "name": "金", "mass": 197.0, "category": "过渡金属", "color": "#FFD700"},
    {"number": 80, "symbol": "Hg", "name": "汞", "mass": 200.6, "category": "过渡金属", "color": "#795548"},
    {"number": 81, "symbol": "Tl", "name": "铊", "mass": 204.4, "category": "贫金属", "color": "#607D8B"},
    {"number": 82, "symbol": "Pb", "name": "铅", "mass": 207.2, "category": "贫金属", "color": "#607D8B"},
    {"number": 83, "symbol": "Bi", "name": "铋", "mass": 209.0, "category": "贫金属", "color": "#607D8B"},
    {"number": 84, "symbol": "Po", "name": "钋", "mass": 209.0, "category": "类金属", "color": "#00BCD4"},
    {"number": 85, "symbol": "At", "name": "砹", "mass": 210.0, "category": "卤素", "color": "#03A9F4"},
    {"number": 86, "symbol": "Rn", "name": "氡", "mass": 222.0, "category": "稀有气体", "color": "#9C27B0"},
    {"number": 87, "symbol": "Fr", "name": "钫", "mass": 223.0, "category": "碱金属", "color": "#F44336"},
    {"number": 88, "symbol": "Ra", "name": "镭", "mass": 226.0, "category": "碱土金属", "color": "#FF9800"},
    {"number": 89, "symbol": "Ac", "name": "锕", "mass": 227.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 90, "symbol": "Th", "name": "钍", "mass": 232.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 91, "symbol": "Pa", "name": "镤", "mass": 231.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 92, "symbol": "U", "name": "铀", "mass": 238.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 93, "symbol": "Np", "name": "镎", "mass": 237.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 94, "symbol": "Pu", "name": "钚", "mass": 244.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 95, "symbol": "Am", "name": "镅", "mass": 243.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 96, "symbol": "Cm", "name": "锔", "mass": 247.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 97, "symbol": "Bk", "name": "锫", "mass": 247.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 98, "symbol": "Cf", "name": "锎", "mass": 251.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 99, "symbol": "Es", "name": "锿", "mass": 252.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 100, "symbol": "Fm", "name": "镄", "mass": 257.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 101, "symbol": "Md", "name": "钔", "mass": 258.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 102, "symbol": "No", "name": "锘", "mass": 259.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 103, "symbol": "Lr", "name": "铹", "mass": 266.0, "category": "锕系", "color": "#CDDC39"},
    {"number": 104, "symbol": "Rf", "name": "𬬻", "mass": 267.0, "category": "过渡金属", "color": "#795548"},
    {"number": 105, "symbol": "Db", "name": "𬭊", "mass": 268.0, "category": "过渡金属", "color": "#795548"},
    {"number": 106, "symbol": "Sg", "name": "𬭳", "mass": 269.0, "category": "过渡金属", "color": "#795548"},
    {"number": 107, "symbol": "Bh", "name": "𬭛", "mass": 270.0, "category": "过渡金属", "color": "#795548"},
    {"number": 108, "symbol": "Hs", "name": "𬭶", "mass": 269.0, "category": "过渡金属", "color": "#795548"},
    {"number": 109, "symbol": "Mt", "name": "鿏", "mass": 278.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 110, "symbol": "Ds", "name": "𫟼", "mass": 281.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 111, "symbol": "Rg", "name": "𬬭", "mass": 282.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 112, "symbol": "Cn", "name": "鿔", "mass": 285.0, "category": "过渡金属", "color": "#795548"},
    {"number": 113, "symbol": "Nh", "name": "鿭", "mass": 286.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 114, "symbol": "Fl", "name": "𫓧", "mass": 289.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 115, "symbol": "Mc", "name": "镆", "mass": 290.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 116, "symbol": "Lv", "name": "𫟷", "mass": 293.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 117, "symbol": "Ts", "name": "石田", "mass": 294.0, "category": "未知", "color": "#9E9E9E"},
    {"number": 118, "symbol": "Og", "name": "奥气", "mass": 294.0, "category": "未知", "color": "#9E9E9E"},
]

CATEGORY_INFO = {
    "非金属": {"color": "#4CAF50", "name_en": "Nonmetal"},
    "稀有气体": {"color": "#9C27B0", "name_en": "Noble Gas"},
    "碱金属": {"color": "#F44336", "name_en": "Alkali Metal"},
    "碱土金属": {"color": "#FF9800", "name_en": "Alkaline Earth"},
    "类金属": {"color": "#00BCD4", "name_en": "Metalloid"},
    "贫金属": {"color": "#607D8B", "name_en": "Post-transition"},
    "卤素": {"color": "#03A9F4", "name_en": "Halogen"},
    "过渡金属": {"color": "#795548", "name_en": "Transition Metal"},
    "镧系": {"color": "#8BC34A", "name_en": "Lanthanide"},
    "锕系": {"color": "#CDDC39", "name_en": "Actinide"},
    "未知": {"color": "#9E9E9E", "name_en": "Unknown"},
}


# ============ 美观的按钮组件 ============
class ModernButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(50)
        font = QFont("Microsoft YaHei", 11)
        self.setFont(font)

    def setHoverStyle(self):
        self.setStyleSheet("""
            ModernButton {
                background-color: #1976D2;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 15px 30px;
            }
        """)


# ============ 元素格子组件 ============
class ElementCell(QFrame):
    clicked = pyqtSignal(dict)

    def __init__(self, element, parent=None):
        super().__init__(parent)
        self.element = element
        self.setFixedSize(55, 62)
        self.setFrameStyle(QFrame.NoFrame)
        self.is_highlighted = False
        self.is_wrong = False
        self.is_correct = False
        self.is_selected = False

    def setHighlight(self, highlight=True):
        self.is_highlighted = highlight
        self.update()

    def setWrong(self):
        self.is_wrong = True
        self.update()
        QTimer.singleShot(600, self.clearState)

    def setCorrect(self):
        self.is_correct = True
        self.update()

    def clearState(self):
        self.is_wrong = False
        self.is_correct = False
        self.is_selected = False
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = self.rect()
        radius = 8

        # 颜色处理
        base_color = QColor(self.element["color"])
        if self.is_correct:
            paint_color = QColor("#4CAF50")
        elif self.is_wrong:
            paint_color = QColor("#F44336")
        elif self.is_highlighted:
            paint_color = base_color.lighter(130)
        elif self.is_selected:
            paint_color = base_color.lighter(110)
        else:
            paint_color = base_color

        # 绘制圆角矩形背景
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(paint_color))
        painter.drawRoundedRect(rect.adjusted(1, 1, -1, -1), radius, radius)

        # 绘制边框
        border_color = paint_color.darker(120)
        painter.setPen(QPen(border_color, 1.5))
        painter.setBrush(Qt.NoBrush)
        painter.drawRoundedRect(rect.adjusted(1, 1, -1, -1), radius, radius)

        # 绘制文字
        painter.setPen(Qt.white if paint_color.value() < 150 else Qt.black)

        # 原子序数
        font = QFont("Arial", 6)
        painter.setFont(font)
        painter.drawText(4, 10, str(self.element["number"]))

        # 元素符号
        font = QFont("Arial", 11, QFont.Bold)
        painter.setFont(font)
        painter.drawText(self.rect(), Qt.AlignCenter, self.element["symbol"])

        # 中文名
        font = QFont("Microsoft YaHei", 6)
        painter.setFont(font)
        painter.drawText(4, 58, self.element["name"])

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.clicked.emit(self.element)


# ============ 渐变标签 ============
class GradientLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setAlignment(Qt.AlignCenter)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        gradient = QLinearGradient(0, 0, self.width(), 0)
        gradient.setColorAt(0, QColor("#667eea"))
        gradient.setColorAt(1, QColor("#764ba2"))

        painter.setBrush(gradient)
        painter.setPen(Qt.NoPen)

        rect = self.rect()
        radius = 10
        path = QPainterPath()
        path.addRoundedRect(rect, radius, radius)
        painter.fillPath(path, gradient)

        painter.setPen(Qt.white)
        font = QFont("Microsoft YaHei", 16, QFont.Bold)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignCenter, self.text())


# ============ 主窗口 ============
class PeriodicTableApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.total_questions = 0
        self.current_game = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("元素周期表学习桌游")
        self.setGeometry(100, 100, 1280, 900)
        self.setStyleSheet("background-color: #1a1a2e;")

        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # 顶部标题栏
        header_widget = QWidget()
        header_widget.setStyleSheet("""
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #667eea, stop:1 #764ba2);
            border-radius: 15px;
            padding: 15px;
        """)
        header_layout = QHBoxLayout(header_widget)

        title_label = QLabel("⚛ 元素周期表学习桌游")
        title_label.setFont(QFont("Microsoft YaHei", 22, QFont.Bold))
        title_label.setStyleSheet("color: white; background: none;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        self.score_label = QLabel("🎯 得分: 0 / 0")
        self.score_label.setFont(QFont("Arial", 14))
        self.score_label.setStyleSheet("color: white; background: none;")
        header_layout.addWidget(self.score_label)

        main_layout.addWidget(header_widget)

        # 堆叠窗口
        self.stack = QStackedWidget()
        main_layout.addWidget(self.stack)

        # 创建页面
        self.createMainMenu()
        self.createPeriodicTablePage()
        self.createMemoryGamePage()
        self.createQuizGamePage()
        self.createMatchingGamePage()
        self.createCategoryGamePage()

        # 默认显示主菜单
        self.stack.setCurrentIndex(0)

    def createMainMenu(self):
        """创建精美主菜单"""
        page = QWidget()
        page.setStyleSheet("background-color: #1a1a2e;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(25)

        # 欢迎语
        welcome = QLabel("🎓 欢迎来到元素周期表学习桌游！")
        welcome.setFont(QFont("Microsoft YaHei", 28, QFont.Bold))
        welcome.setAlignment(Qt.AlignCenter)
        welcome.setStyleSheet("color: #667eea; background: none;")
        layout.addWidget(welcome)

        subtitle = QLabel("选择你想要玩的游戏，开始学习元素知识吧！")
        subtitle.setFont(QFont("Microsoft YaHei", 12))
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #888; background: none;")
        layout.addWidget(subtitle)

        layout.addSpacing(30)

        # 游戏按钮
        games = [
            ("📊", "浏览周期表", "学习所有元素的信息", 1, "#4CAF50"),
            ("🧠", "记忆游戏", "记住元素的位置，挑战你的记忆力", 2, "#FF9800"),
            ("❓", "答题挑战", "回答元素相关问题，测试你的知识", 3, "#03A9F4"),
            ("🔗", "配对游戏", "将元素符号与中文名称配对", 4, "#9C27B0"),
            ("🏷️", "分类游戏", "快速识别不同类别的元素", 5, "#F44336"),
        ]

        for icon, name, desc, page_index, color in games:
            btn = QPushButton(f"{icon}  {name}\n{desc}")
            btn.setFont(QFont("Microsoft YaHei", 13))
            btn.setMinimumHeight(80)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {color};
                    color: white;
                    border: none;
                    border-radius: 15px;
                    padding: 15px;
                }}
                QPushButton:hover {{
                    background-color: {color}dd;
                    transform: scale(1.02);
                }}
            """)
            btn.clicked.connect(lambda _, i=page_index: self.switchPage(i))
            layout.addWidget(btn)

        layout.addStretch()

        # 图例
        legend_widget = QWidget()
        legend_widget.setStyleSheet("""
            background-color: #16213e;
            border-radius: 10px;
            padding: 15px;
        """)
        legend_layout = QHBoxLayout(legend_widget)

        legend_title = QLabel("元素类别图例：")
        legend_title.setFont(QFont("Microsoft YaHei", 10, QFont.Bold))
        legend_title.setStyleSheet("color: white; background: none;")
        legend_layout.addWidget(legend_title)

        for cat, info in CATEGORY_INFO.items():
            color = info["color"]
            label = QLabel(f"● {cat}")
            label.setFont(QFont("Arial", 9))
            label.setStyleSheet(f"color: {color}; background: none;")
            legend_layout.addWidget(label)

        legend_layout.addStretch()
        layout.addWidget(legend_widget)

        self.stack.addWidget(page)

    def createPeriodicTablePage(self):
        """创建周期表浏览页面"""
        page = QWidget()
        page.setStyleSheet("background-color: #1a1a2e;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(10, 10, 10, 10)

        # 说明
        info = QLabel("📖 点击任意元素查看详细信息")
        info.setFont(QFont("Microsoft YaHei", 12))
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("color: #888; background: none; padding: 10px;")
        layout.addWidget(info)

        # 周期表网格
        grid = QGridLayout()
        grid.setSpacing(3)

        # 元素位置计算
        def get_position(number):
            if number <= 2:
                return (0, number - 1)
            elif number <= 10:
                return (1, number - 3)
            elif number <= 18:
                return (2, number - 11)
            elif number <= 36:
                return (3, number - 19)
            elif number <= 54:
                return (4, number - 37)
            elif number <= 56 or number == 71:
                return (5, number - 57 if number <= 56 else 14)
            elif number <= 86 or number == 103:
                return (6, number - 89 if number <= 86 else 14)
            else:
                return (7, number - 103)

        self.table_cells = {}
        for element in ELEMENTS:
            cell = ElementCell(element)
            cell.clicked.connect(self.showElementInfo)
            row, col = get_position(element["number"])
            grid.addWidget(cell, row, col)
            self.table_cells[element["number"]] = cell

        layout.addLayout(grid)

        # 返回按钮
        back_btn = QPushButton("← 返回主菜单")
        back_btn.setFont(QFont("Microsoft YaHei", 11))
        back_btn.setMinimumHeight(45)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #333;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #555;
            }
        """)
        back_btn.clicked.connect(lambda: self.switchPage(0))
        layout.addWidget(back_btn)

        self.stack.addWidget(page)

    def showElementInfo(self, element):
        """显示元素详细信息"""
        info_text = f"""
╔══════════════════════════════════╗
║       ⚛  {element['symbol']} 元素信息              ║
╠══════════════════════════════════╣
║  中文名称：{element['name']}                    ║
║  原子序数：{element['number']}                      ║
║  相对原子质量：{element['mass']}              ║
║  元素类别：{element['category']}                 ║
╚══════════════════════════════════╝
        """
        msg = QMessageBox(self)
        msg.setWindowTitle("元素信息")
        msg.setText(f"""
            <div style="text-align: center; font-size: 16px;">
            <h2 style="color: {element['color']};">{element['symbol']} - {element['name']}</h2>
            <p><b>原子序数：</b>{element['number']}</p>
            <p><b>相对原子质量：</b>{element['mass']}</p>
            <p><b>类别：</b>{element['category']}</p>
            </div>
        """)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background-color: #1a1a2e;
            }}
            QMessageBox QLabel {{
                color: white;
            }}
        """)
        msg.exec_()

    def createMemoryGamePage(self):
        """创建记忆游戏页面"""
        page = QWidget()
        page.setStyleSheet("background-color: #1a1a2e;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(15, 15, 15, 15)

        # 说明
        info = QLabel("🧠 记忆游戏：记住目标元素的位置，然后找到它！")
        info.setFont(QFont("Microsoft YaHei", 12))
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("color: #FF9800; background: none; padding: 8px;")
        layout.addWidget(info)

        # 目标显示
        target_widget = QWidget()
        target_widget.setStyleSheet("""
            background-color: #FF9800;
            border-radius: 15px;
            padding: 15px;
        """)
        target_layout = QHBoxLayout(target_widget)

        target_layout.addStretch()
        self.memory_target = QLabel("点击开始游戏")
        self.memory_target.setFont(QFont("Microsoft YaHei", 20, QFont.Bold))
        self.memory_target.setStyleSheet("color: white; background: none;")
        target_layout.addWidget(self.memory_target)
        target_layout.addStretch()

        layout.addWidget(target_widget)

        # 简化版周期表
        grid = QGridLayout()
        grid.setSpacing(3)

        self.memory_cells = {}
        target_elements = [e for e in ELEMENTS if e["number"] <= 36]

        for element in target_elements:
            cell = ElementCell(element)
            cell.clicked.connect(self.memoryCellClicked)
            row = (element["number"] - 1) // 18
            col = (element["number"] - 1) % 18
            grid.addWidget(cell, row, col)
            self.memory_cells[element["number"]] = cell

        layout.addLayout(grid)

        # 控制按钮
        btn_layout = QHBoxLayout()
        start_btn = QPushButton("🎮 开始游戏")
        start_btn.setFont(QFont("Microsoft YaHei", 12))
        start_btn.setMinimumHeight(45)
        start_btn.setCursor(Qt.PointingHandCursor)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #FFA726;
            }
        """)
        start_btn.clicked.connect(self.startMemoryGame)
        btn_layout.addWidget(start_btn)

        back_btn = QPushButton("← 返回")
        back_btn.setFont(QFont("Microsoft YaHei", 11))
        back_btn.setMinimumHeight(45)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #333;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #555;
            }
        """)
        back_btn.clicked.connect(lambda: self.switchPage(0))
        btn_layout.addWidget(back_btn)
        layout.addLayout(btn_layout)

        self.memory_target_element = None

        self.stack.addWidget(page)

    def startMemoryGame(self):
        """开始记忆游戏"""
        if self.memory_target_element:
            self.memory_cells[self.memory_target_element["number"]].setHighlight(False)

        numbers = list(self.memory_cells.keys())
        self.memory_target_element = ELEMENTS[numbers[random.randint(0, len(numbers) - 1)] - 1]

        self.memory_cells[self.memory_target_element["number"]].setHighlight(True)
        self.memory_target.setText(f"找: {self.memory_target_element['name']} ({self.memory_target_element['symbol']}) - 原子序数 {self.memory_target_element['number']}")

    def memoryCellClicked(self, element):
        """记忆游戏格子点击"""
        if not self.memory_target_element:
            return

        if element["number"] == self.memory_target_element["number"]:
            self.memory_cells[element["number"]].setCorrect()
            self.score += 1
            self.total_questions += 1
            self.updateScore()
            QTimer.singleShot(800, self.startMemoryGame)
        else:
            self.memory_cells[element["number"]].setWrong()

    def createQuizGamePage(self):
        """创建答题游戏页面"""
        page = QWidget()
        page.setStyleSheet("background-color: #1a1a2e;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # 说明
        info = QLabel("❓ 答题挑战：回答元素相关问题！")
        info.setFont(QFont("Microsoft YaHei", 12))
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("color: #03A9F4; background: none;")
        layout.addWidget(info)

        # 问题卡片
        question_card = QWidget()
        question_card.setStyleSheet("""
            background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2196F3, stop:1 #1976D2);
            border-radius: 15px;
            padding: 25px;
        """)
        question_layout = QVBoxLayout(question_card)

        self.quiz_question = QLabel("点击开始答题")
        self.quiz_question.setFont(QFont("Microsoft YaHei", 18, QFont.Bold))
        self.quiz_question.setAlignment(Qt.AlignCenter)
        self.quiz_question.setStyleSheet("color: white; background: none;")
        question_layout.addWidget(self.quiz_question)

        layout.addWidget(question_card)

        # 选项按钮
        self.quiz_buttons = []
        btn_layout = QGridLayout()
        btn_layout.setSpacing(10)

        for i in range(4):
            btn = QPushButton()
            btn.setFont(QFont("Microsoft YaHei", 14))
            btn.setMinimumHeight(60)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #16213e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 12px;
                }
                QPushButton:hover {
                    background-color: #1f3460;
                    border-color: #03A9F4;
                }
            """)
            btn.clicked.connect(lambda _, idx=i: self.quizAnswer(idx))
            btn_layout.addWidget(btn, i // 2, i % 2)
            self.quiz_buttons.append(btn)
        layout.addLayout(btn_layout)

        # 进度条
        self.quiz_progress = QProgressBar()
        self.quiz_progress.setStyleSheet("""
            QProgressBar {
                background-color: #333;
                border: none;
                border-radius: 5px;
                height: 10px;
            }
            QProgressBar::chunk {
                background-color: #03A9F4;
                border-radius: 5px;
            }
        """)
        layout.addWidget(self.quiz_progress)

        # 控制按钮
        btn_layout2 = QHBoxLayout()
        start_btn = QPushButton("🚀 开始答题")
        start_btn.setFont(QFont("Microsoft YaHei", 12))
        start_btn.setMinimumHeight(45)
        start_btn.setCursor(Qt.PointingHandCursor)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #03A9F4;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #0288D1;
            }
        """)
        start_btn.clicked.connect(self.startQuiz)
        btn_layout2.addWidget(start_btn)

        back_btn = QPushButton("← 返回")
        back_btn.setFont(QFont("Microsoft YaHei", 11))
        back_btn.setMinimumHeight(45)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #333;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #555;
            }
        """)
        back_btn.clicked.connect(lambda: self.switchPage(0))
        btn_layout2.addWidget(back_btn)
        layout.addLayout(btn_layout2)

        self.quiz_current = 0
        self.quiz_questions = []
        self.quiz_correct_element = None

        self.stack.addWidget(page)

    def startQuiz(self):
        """开始答题"""
        self.quiz_current = 0
        self.quiz_progress.setValue(0)
        self.quiz_questions = random.sample([e for e in ELEMENTS if e["number"] <= 36], min(10, 36))
        self.nextQuizQuestion()

    def nextQuizQuestion(self):
        """下一题"""
        if self.quiz_current >= len(self.quiz_questions):
            QMessageBox.information(self, "🎉 完成", f"答题结束！\n最终得分: {self.score}/{self.total_questions}")
            return

        element = self.quiz_questions[self.quiz_current]
        self.quiz_progress.setValue((self.quiz_current + 1) * 10)

        q_type = random.randint(0, 2)
        if q_type == 0:
            self.quiz_question.setText(f"元素 {element['name']} 的原子序数是？")
            answers = [element["number"]]
            others = [e["number"] for e in self.quiz_questions if e != element and e["number"] not in answers]
            answers.extend(random.sample(others, min(3, len(others))))
            self.quiz_answer_options = [(str(a), a == element["number"]) for a in answers]
        elif q_type == 1:
            self.quiz_question.setText(f"原子序数为 {element['number']} 的元素是？")
            answers = [element["name"]]
            others = [e["name"] for e in self.quiz_questions if e != element and e["name"] not in answers]
            answers.extend(random.sample(others, min(3, len(others))))
            self.quiz_answer_options = [(a, a == element["name"]) for a in answers]
        else:
            self.quiz_question.setText(f"元素符号 {element['symbol']} 对应的元素名称是？")
            answers = [element["name"]]
            others = [e["name"] for e in self.quiz_questions if e != element and e["name"] not in answers]
            answers.extend(random.sample(others, min(3, len(others))))
            self.quiz_answer_options = [(a, a == element["name"]) for a in answers]

        random.shuffle(self.quiz_answer_options)

        for i, btn in enumerate(self.quiz_buttons):
            if i < len(self.quiz_answer_options):
                btn.setText(self.quiz_answer_options[i][0])
                btn.setVisible(True)
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: #16213e;
                        color: white;
                        border: 2px solid #333;
                        border-radius: 12px;
                    }
                    QPushButton:hover {
                        background-color: #1f3460;
                        border-color: #03A9F4;
                    }
                """)
            else:
                btn.setVisible(False)

        self.quiz_current += 1

    def quizAnswer(self, idx):
        """回答问题"""
        if idx >= len(self.quiz_answer_options):
            return

        answer, is_correct = self.quiz_answer_options[idx]

        if is_correct:
            self.score += 1
            self.total_questions += 1
            self.updateScore()
            self.quiz_buttons[idx].setStyleSheet("""
                QPushButton {
                    background-color: #4CAF50;
                    color: white;
                    border: 2px solid #4CAF50;
                    border-radius: 12px;
                }
            """)
        else:
            self.total_questions += 1
            self.updateScore()
            self.quiz_buttons[idx].setStyleSheet("""
                QPushButton {
                    background-color: #F44336;
                    color: white;
                    border: 2px solid #F44336;
                    border-radius: 12px;
                }
            """)

        QTimer.singleShot(1000, self.nextQuizQuestion)

    def createMatchingGamePage(self):
        """创建配对游戏页面"""
        page = QWidget()
        page.setStyleSheet("background-color: #1a1a2e;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # 说明
        info = QLabel("🔗 配对游戏：将元素符号与中文名称配对！")
        info.setFont(QFont("Microsoft YaHei", 12))
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("color: #9C27B0; background: none;")
        layout.addWidget(info)

        # 游戏区域
        game_layout = QHBoxLayout()
        game_layout.setSpacing(30)

        # 左侧
        left_widget = QWidget()
        left_widget.setStyleSheet("background-color: #16213e; border-radius: 15px; padding: 15px;")
        left_layout = QVBoxLayout(left_widget)

        left_label = QLabel("⚛ 元素符号")
        left_label.setFont(QFont("Microsoft YaHei", 14, QFont.Bold))
        left_label.setStyleSheet("color: white; background: none;")
        left_layout.addWidget(left_label)

        self.matching_symbol_btns = []
        for i in range(8):
            btn = QPushButton()
            btn.setFont(QFont("Arial", 16, QFont.Bold))
            btn.setMinimumHeight(55)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #1a1a2e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    border-color: #9C27B0;
                }
            """)
            left_layout.addWidget(btn)
            self.matching_symbol_btns.append(btn)

        game_layout.addWidget(left_widget)

        # 右侧
        right_widget = QWidget()
        right_widget.setStyleSheet("background-color: #16213e; border-radius: 15px; padding: 15px;")
        right_layout = QVBoxLayout(right_widget)

        right_label = QLabel("📝 中文名称")
        right_label.setFont(QFont("Microsoft YaHei", 14, QFont.Bold))
        right_label.setStyleSheet("color: white; background: none;")
        right_layout.addWidget(right_label)

        self.matching_name_btns = []
        for i in range(8):
            btn = QPushButton()
            btn.setFont(QFont("Microsoft YaHei", 12))
            btn.setMinimumHeight(55)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #1a1a2e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    border-color: #9C27B0;
                }
            """)
            right_layout.addWidget(btn)
            self.matching_name_btns.append(btn)

        game_layout.addWidget(right_widget)

        layout.addLayout(game_layout)

        # 结果显示
        self.matching_result = QLabel()
        self.matching_result.setFont(QFont("Microsoft YaHei", 14))
        self.matching_result.setAlignment(Qt.AlignCenter)
        self.matching_result.setStyleSheet("color: #4CAF50; background: none; padding: 10px;")
        layout.addWidget(self.matching_result)

        # 控制按钮
        btn_layout = QHBoxLayout()
        start_btn = QPushButton("🎮 开始配对")
        start_btn.setFont(QFont("Microsoft YaHei", 12))
        start_btn.setMinimumHeight(45)
        start_btn.setCursor(Qt.PointingHandCursor)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #9C27B0;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #AB47BC;
            }
        """)
        start_btn.clicked.connect(self.startMatching)
        btn_layout.addWidget(start_btn)

        back_btn = QPushButton("← 返回")
        back_btn.setFont(QFont("Microsoft YaHei", 11))
        back_btn.setMinimumHeight(45)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #333;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #555;
            }
        """)
        back_btn.clicked.connect(lambda: self.switchPage(0))
        btn_layout.addWidget(back_btn)
        layout.addLayout(btn_layout)

        self.matching_selected_symbol = None
        self.matching_selected_name = None
        self.matching_pairs = []

        self.stack.addWidget(page)

    def startMatching(self):
        """开始配对游戏"""
        elements = random.sample([e for e in ELEMENTS if e["number"] <= 36], 8)
        self.matching_pairs = [(e["symbol"], e["name"]) for e in elements]

        symbols = [p[0] for p in self.matching_pairs]
        names = [p[1] for p in self.matching_pairs]
        random.shuffle(symbols)
        random.shuffle(names)

        for i, btn in enumerate(self.matching_symbol_btns):
            btn.setText(symbols[i])
            btn.setEnabled(True)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #1a1a2e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    border-color: #9C27B0;
                }
            """)
            btn.clicked.connect(lambda _, idx=i: self.matchingSymbolClicked(idx))

        for i, btn in enumerate(self.matching_name_btns):
            btn.setText(names[i])
            btn.setEnabled(True)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #1a1a2e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    border-color: #9C27B0;
                }
            """)
            btn.clicked.connect(lambda _, idx=i: self.matchingNameClicked(idx))

        self.matching_result.setText("")
        self.matching_selected_symbol = None
        self.matching_selected_name = None

    def matchingSymbolClicked(self, idx):
        """点击符号"""
        btn = self.matching_symbol_btns[idx]
        if not btn.isEnabled():
            return

        for b in self.matching_symbol_btns:
            b.setStyleSheet("""
                QPushButton {
                    background-color: #1a1a2e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 10px;
                }
            """)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #9C27B0;
                color: white;
                border: 2px solid #9C27B0;
                border-radius: 10px;
            }
        """)
        self.matching_selected_symbol = idx
        self.checkMatching()

    def matchingNameClicked(self, idx):
        """点击名称"""
        btn = self.matching_name_btns[idx]
        if not btn.isEnabled():
            return

        for b in self.matching_name_btns:
            b.setStyleSheet("""
                QPushButton {
                    background-color: #1a1a2e;
                    color: white;
                    border: 2px solid #333;
                    border-radius: 10px;
                }
            """)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #9C27B0;
                color: white;
                border: 2px solid #9C27B0;
                border-radius: 10px;
            }
        """)
        self.matching_selected_name = idx
        self.checkMatching()

    def checkMatching(self):
        """检查配对"""
        if self.matching_selected_symbol is None or self.matching_selected_name is None:
            return

        symbol = self.matching_symbol_btns[self.matching_selected_symbol].text()
        name = self.matching_name_btns[self.matching_selected_name].text()

        if (symbol, name) in self.matching_pairs:
            self.matching_symbol_btns[self.matching_selected_symbol].setEnabled(False)
            self.matching_symbol_btns[self.matching_selected_symbol].setStyleSheet("""
                QPushButton {
                    background-color: #4CAF50;
                    color: white;
                    border: 2px solid #4CAF50;
                    border-radius: 10px;
                }
            """)
            self.matching_name_btns[self.matching_selected_name].setEnabled(False)
            self.matching_name_btns[self.matching_selected_name].setStyleSheet("""
                QPushButton {
                    background-color: #4CAF50;
                    color: white;
                    border: 2px solid #4CAF50;
                    border-radius: 10px;
                }
            """)
            self.score += 1
            self.total_questions += 1
            self.updateScore()
            self.matching_result.setText(f"✅ 正确配对: {symbol} - {name}")
        else:
            self.matching_symbol_btns[self.matching_selected_symbol].setStyleSheet("""
                QPushButton {
                    background-color: #F44336;
                    color: white;
                    border: 2px solid #F44336;
                    border-radius: 10px;
                }
            """)
            self.matching_name_btns[self.matching_selected_name].setStyleSheet("""
                QPushButton {
                    background-color: #F44336;
                    color: white;
                    border: 2px solid #F44336;
                    border-radius: 10px;
                }
            """)
            QTimer.singleShot(500, self.resetMatchingColors)

        self.matching_selected_symbol = None
        self.matching_selected_name = None

    def resetMatchingColors(self):
        """重置颜色"""
        for btn in self.matching_symbol_btns:
            if btn.isEnabled():
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: #1a1a2e;
                        color: white;
                        border: 2px solid #333;
                        border-radius: 10px;
                    }
                """)
        for btn in self.matching_name_btns:
            if btn.isEnabled():
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: #1a1a2e;
                        color: white;
                        border: 2px solid #333;
                        border-radius: 10px;
                    }
                """)

    def createCategoryGamePage(self):
        """创建分类游戏页面"""
        page = QWidget()
        page.setStyleSheet("background-color: #1a1a2e;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # 说明
        info = QLabel("🏷️ 分类游戏：点击所有指定类别的元素！")
        info.setFont(QFont("Microsoft YaHei", 12))
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("color: #F44336; background: none; padding: 8px;")
        layout.addWidget(info)

        # 目标显示
        target_widget = QWidget()
        target_widget.setStyleSheet("""
            background-color: #F44336;
            border-radius: 12px;
            padding: 12px;
        """)
        target_layout = QHBoxLayout(target_widget)

        target_layout.addStretch()
        self.category_target = QLabel("点击开始游戏")
        self.category_target.setFont(QFont("Microsoft YaHei", 18, QFont.Bold))
        self.category_target.setStyleSheet("color: white; background: none;")
        target_layout.addWidget(self.category_target)
        target_layout.addStretch()

        layout.addWidget(target_widget)

        # 简化版周期表
        grid = QGridLayout()
        grid.setSpacing(3)

        self.category_cells = {}
        for element in ELEMENTS:
            if element["number"] <= 36:
                cell = ElementCell(element)
                cell.clicked.connect(self.categoryCellClicked)
                row = (element["number"] - 1) // 18
                col = (element["number"] - 1) % 18
                grid.addWidget(cell, row, col)
                self.category_cells[element["number"]] = cell

        layout.addLayout(grid)

        # 进度显示
        self.category_progress = QLabel("0 / 0")
        self.category_progress.setFont(QFont("Arial", 14))
        self.category_progress.setAlignment(Qt.AlignCenter)
        self.category_progress.setStyleSheet("color: white; background: #333; padding: 8px; border-radius: 8px;")
        layout.addWidget(self.category_progress)

        # 控制按钮
        btn_layout = QHBoxLayout()
        start_btn = QPushButton("🎮 开始游戏")
        start_btn.setFont(QFont("Microsoft YaHei", 12))
        start_btn.setMinimumHeight(45)
        start_btn.setCursor(Qt.PointingHandCursor)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #F44336;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #EF5350;
            }
        """)
        start_btn.clicked.connect(self.startCategoryGame)
        btn_layout.addWidget(start_btn)

        back_btn = QPushButton("← 返回")
        back_btn.setFont(QFont("Microsoft YaHei", 11))
        back_btn.setMinimumHeight(45)
        back_btn.setCursor(Qt.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #333;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
            }
            QPushButton:hover {
                background-color: #555;
            }
        """)
        back_btn.clicked.connect(lambda: self.switchPage(0))
        btn_layout.addWidget(back_btn)
        layout.addLayout(btn_layout)

        self.category_target_type = None
        self.category_found = 0
        self.category_total = 0
        self.category_correct_numbers = []

        self.stack.addWidget(page)

    def startCategoryGame(self):
        """开始分类游戏"""
        for cell in self.category_cells.values():
            cell.setHighlight(False)
            cell.setCorrect(False)
            cell.clearState()

        target_categories = ["碱金属", "卤素", "稀有气体", "过渡金属", "碱土金属", "非金属"]
        self.category_target_type = random.choice(target_categories)

        color = CATEGORY_INFO.get(self.category_target_type, {}).get("color", "#F44336")
        self.category_target.setText(f"请点击所有【{self.category_target_type}】元素！")
        self.category_target.parent().setStyleSheet(f"background-color: {color}; border-radius: 12px; padding: 12px;")

        elements_in_category = [e for e in ELEMENTS if e["category"] == self.category_target_type and e["number"] <= 36]
        self.category_total = len(elements_in_category)
        self.category_found = 0
        self.category_correct_numbers = [e["number"] for e in elements_in_category]

        self.category_progress.setText(f"{self.category_found} / {self.category_total}")

    def categoryCellClicked(self, element):
        """分类游戏格子点击"""
        if not self.category_target_type:
            return

        cell = self.category_cells[element["number"]]

        if element["category"] == self.category_target_type:
            cell.setCorrect()
            self.category_found += 1
            self.score += 1
            self.total_questions += 1
            self.updateScore()
            self.category_progress.setText(f"{self.category_found} / {self.category_total}")

            if self.category_found >= self.category_total:
                QMessageBox.information(self, "🎉 完成", f"太棒了！找到了所有 {self.category_total} 个{self.category_target_type}！")
                self.category_target_type = None
        else:
            cell.setWrong()

    def switchPage(self, index):
        """切换页面"""
        self.stack.setCurrentIndex(index)

    def updateScore(self):
        """更新分数显示"""
        self.score_label.setText(f"🎯 得分: {self.score} / {self.total_questions}")


# ============ 主程序入口 ============
def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # 设置字体
    font = QFont("Microsoft YaHei", 10)
    app.setFont(font)

    window = PeriodicTableApp()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
