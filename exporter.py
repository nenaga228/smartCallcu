import csv

class DataExporter:
    @staticmethod
    def export_history_to_csv(filename, history_data):
        try:
            with open(filename, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Выражение', 'Результат', 'Время'])
                for row in history_data:
                    writer.writerow(row)
            return True
        except Exception:
            return False

    @staticmethod
    def export_graph_to_image(filename, figure):
        try:
            figure.savefig(filename, bbox_inches='tight', dpi=300, facecolor='#1e1e24')
            return True
        except Exception:
            return False