import sys
import numpy as np
from PyQt6.QtWidgets import QApplication, QMessageBox, QFileDialog
from model import CalculatorModel
from view import CalculatorView
from database import CalculatorDB
from exporter import DataExporter

class CalculatorPresenter:
    def __init__(self, model, view, db):
        self.model = model
        self.view = view
        self.db = db
        self.current_user_id = 1
        self.styles_map = {
            "Сплошная (-)": "-",
            "Пунктир (--)": "--",
            "Точки (.)": ".",
            "Штрихпунктир (-.)": "-."
        }

        self.view.calc_btn.clicked.connect(self.handle_calculate)
        self.view.plot_btn.clicked.connect(self.handle_plot)
        self.view.save_func_btn.clicked.connect(self.handle_save_favorite)
        self.view.export_btn.clicked.connect(self.handle_export)
        self.view.fav_list.itemClicked.connect(self.handle_fav_click)

        for btn in self.view.sym_buttons:
            btn.clicked.connect(self.handle_symbol_click)

        self.update_history_view()
        self.update_favorites_view()

    def handle_symbol_click(self):
        sender = self.view.sender()
        if sender:
            current_text = self.view.input_field.text()
            self.view.input_field.setText(current_text + sender.text())
            self.view.input_field.setFocus()

    def handle_calculate(self):
        expr = self.view.input_field.text()
        if not expr: return
        res = self.model.calculate(expr, x_val=0)
        self.db.add_history(self.current_user_id, expr, str(res))
        self.view.input_field.setText(str(res))
        self.update_history_view()

    def handle_plot(self):
        expr = self.view.input_field.text()
        if not expr: return

        try:
            limit = int(self.view.range_input.text())
            if limit <= 0:
                limit = 10
        except ValueError:
            limit = 10  
            self.view.range_input.setText("10")

        x_vals = np.linspace(-limit, limit, 1000)
        y_vals = []
        for x in x_vals:
            y = self.model.calculate(expr, x_val=x)
            y_vals.append(y if isinstance(y, (int, float)) else float('nan'))

        mins, maxs = self.model.find_extrema(expr, x_vals)
        
        selected_style = self.view.style_combo.currentText()
        line_style = self.styles_map.get(selected_style, "-")
        
        self.view.plot_graph(x_vals, y_vals, title=f"y = {expr}", line_style=line_style, min_pts=mins, max_pts=maxs)
        
        info_text = ""
        if mins:
            info_text += f"Локальные минимумы (X): {', '.join([f'{pt[0]:.2f}' for pt in mins])}\n"
        if maxs:
            info_text += f"Локальные максимумы (X): {', '.join([f'{pt[0]:.2f}' for pt in maxs])}"
        self.view.info_label.setText(info_text if info_text else "Экстремумы на данном диапазоне не обнаружены.")

    def handle_save_favorite(self):
        expr = self.view.input_field.text()
        if expr and expr != "Ошибка":
            self.db.add_favorite(self.current_user_id, expr)
            self.update_favorites_view()

    def handle_fav_click(self, item):
        self.view.input_field.setText(item.text())

    def handle_export(self):
        csv_path, _ = QFileDialog.getSaveFileName(
            self.view, "Сохранить история вычислений", "", "CSV Files (*.csv)"
        )
        img_path, _ = QFileDialog.getSaveFileName(
            self.view, "Сохранить график функции", "", "PNG Files (*.png)"
        )

        if not csv_path and not img_path:
            return

        success_msg = "Экспорт успешно завершен:\n"
        if csv_path:
            history_data = self.db.get_history(self.current_user_id)
            if DataExporter.export_history_to_csv(csv_path, history_data):
                success_msg += f"- История: {csv_path}\n"
        
        if img_path:
            if DataExporter.export_graph_to_image(img_path, self.view.fig):
                success_msg += f"- График: {img_path}\n"

        QMessageBox.information(self.view, "Экспорт данных", success_msg)

    def update_history_view(self):
        self.view.history_list.clear()
        history = self.db.get_history(self.current_user_id)
        for expr, res, time in history:
            self.view.history_list.addItem(f"[{time[11:16]}] {expr} = {res}")

    def update_favorites_view(self):
        self.view.fav_list.clear()
        favs = self.db.get_favorites(self.current_user_id)
        for fav in favs:
            self.view.fav_list.addItem(fav)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    db = CalculatorDB()
    model = CalculatorModel()
    view = CalculatorView()
    presenter = CalculatorPresenter(model, view, db)
    view.show()
    sys.exit(app.exec())