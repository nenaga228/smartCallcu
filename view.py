from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QPushButton, QLabel, QListWidget, QComboBox, QSpinBox)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class CalculatorView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Умный калькулятор")
        self.setGeometry(100, 100, 1200, 700)
        self.set_dark_theme()

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        main_layout.setSpacing(15)

        left_panel = QVBoxLayout()
        
        left_panel.addWidget(QLabel("Панель спецсимволов и функций:"))
        self.sym_layout = QHBoxLayout()
        self.sym_buttons = []
        symbols = ['x', '^', 'pi', 'e', 'sin(', 'cos(', 'tan(', 'sqrt(', 'log(', 'abs(', '(', ')']
        for sym in symbols:
            btn = QPushButton(sym)
            btn.setObjectName("SymbolBtn")
            self.sym_layout.addWidget(btn)
            self.sym_buttons.append(btn)
        left_panel.addLayout(self.sym_layout)

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Пример: x^2 + sin(x) или abs(x) * pi")
        left_panel.addWidget(QLabel("Выражение / Функция:"))
        left_panel.addWidget(self.input_field)

        settings_layout = QHBoxLayout()
        settings_layout.addWidget(QLabel("Стиль:"))
        self.style_combo = QComboBox()
        self.style_combo.addItems(["Сплошная (-)", "Пунктир (--)", "Точки (.)", "Штрихпунктир (-.)"])
        settings_layout.addWidget(self.style_combo)

        settings_layout.addWidget(QLabel("Диапазон X (±):"))
        self.range_input = QLineEdit()
        self.range_input.setText("10")
        self.range_input.setFixedWidth(50)
        settings_layout.addWidget(self.range_input)
        left_panel.addLayout(settings_layout)

        btn_layout = QHBoxLayout()
        self.calc_btn = QPushButton("Вычислить")
        self.plot_btn = QPushButton("График")
        self.save_func_btn = QPushButton("В избранное")
        self.export_btn = QPushButton("Экспорт")
        
        self.calc_btn.setObjectName("PrimaryBtn")
        self.plot_btn.setObjectName("PrimaryBtn")
        
        btn_layout.addWidget(self.calc_btn)
        btn_layout.addWidget(self.plot_btn)
        btn_layout.addWidget(self.save_func_btn)
        btn_layout.addWidget(self.export_btn)
        left_panel.addLayout(btn_layout)

        left_panel.addWidget(QLabel("История вычислений:"))
        self.history_list = QListWidget()
        left_panel.addWidget(self.history_list)

        left_panel.addWidget(QLabel("Избранные формулы:"))
        self.fav_list = QListWidget()
        left_panel.addWidget(self.fav_list)

        main_layout.addLayout(left_panel, stretch=2)

        right_panel = QVBoxLayout()
        self.fig = Figure(figsize=(5, 4), dpi=100, facecolor='#1e1e24')
        self.canvas = FigureCanvas(self.fig)
        self.ax = self.fig.add_subplot(111)
        self.setup_matplotlib_dark()
        
        right_panel.addWidget(self.canvas, stretch=4)

        self.info_label = QLabel("Точки экстремумов функций отобразятся здесь после построения графика.")
        self.info_label.setWordWrap(True)
        self.info_label.setObjectName("InfoLabel")
        right_panel.addWidget(self.info_label, stretch=1)

        main_layout.addLayout(right_panel, stretch=3)

    def setup_matplotlib_dark(self):
        self.ax.set_facecolor('#1e1e24')
        self.ax.spines['bottom'].set_color('#555555')
        self.ax.spines['top'].set_color('#555555')
        self.ax.spines['left'].set_color('#555555')
        self.ax.spines['right'].set_color('#555555')
        self.ax.tick_params(colors='#ffffff', labelsize=9)
        self.ax.grid(True, linestyle=':', color='#444444')

    def plot_graph(self, x_data, y_data, title, line_style, min_pts=None, max_pts=None):
        self.ax.clear()
        self.setup_matplotlib_dark()
        
        self.ax.plot(x_data, y_data, label=title, color='#ff4a5a', linestyle=line_style, linewidth=2)
        
        if min_pts:
            mx, my = zip(*min_pts)
            self.ax.scatter(mx, my, color='#00adb5', label='Мин', s=40, zorder=5)
        if max_pts:
            kx, ky = zip(*max_pts)
            self.ax.scatter(kx, ky, color='#00ff87', label='Макс', s=40, zorder=5)

        self.ax.axhline(0, color='#888888', linewidth=0.8)
        self.ax.axvline(0, color='#888888', linewidth=0.8)
        self.ax.legend(facecolor='#2a2a32', edgecolor='#444444', labelcolor='white')
        self.canvas.draw()

    def set_dark_theme(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #121214;
            }
            QLabel {
                color: #e1e1e6;
                font-size: 12px;
                font-weight: bold;
            }
            QLineEdit {
                background-color: #202024;
                color: #ffffff;
                border: 1px solid #323238;
                border-radius: 6px;
                padding: 8px;
                font-size: 13px;
                selection-background-color: #ff4a5a;
            }
            QLineEdit:focus {
                border: 1px solid #ff4a5a;
            }
            QComboBox, QSpinBox {
                background-color: #202024;
                color: #ffffff;
                border: 1px solid #323238;
                border-radius: 6px;
                padding: 5px;
                min-width: 80px;
            }
            QPushButton {
                background-color: #29292e;
                color: #e1e1e6;
                border: 1px solid #323238;
                border-radius: 6px;
                padding: 8px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #323238;
                border-color: #44444a;
            }
            QPushButton:pressed {
                background-color: #1c1c1f;
            }
            QPushButton#PrimaryBtn {
                background-color: #ff4a5a;
                color: #ffffff;
                border: none;
            }
            QPushButton#PrimaryBtn:hover {
                background-color: #e03e4d;
            }
            QPushButton#PrimaryBtn:pressed {
                background-color: #b82e3b;
            }
            QPushButton#SymbolBtn {
                background-color: #202024;
                color: #ff4a5a;
                border: 1px solid #323238;
                padding: 5px;
                font-size: 11px;
                min-width: 35px;
            }
            QPushButton#SymbolBtn:hover {
                background-color: #ff4a5a;
                color: #ffffff;
            }
            QListWidget {
                background-color: #202024;
                color: #e1e1e6;
                border: 1px solid #323238;
                border-radius: 6px;
                padding: 5px;
            }
            QListWidget::item {
                padding: 5px;
                border-bottom: 1px solid #29292e;
            }
            QListWidget::item:hover {
                background-color: #29292e;
                border-radius: 4px;
            }
            QLabel#InfoLabel {
                background-color: #202024;
                color: #00ff87;
                border: 1px solid #323238;
                border-radius: 6px;
                padding: 10px;
                font-size: 12px;
                font-weight: normal;
            }
        """)