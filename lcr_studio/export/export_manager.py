from .csv_logger import export_csv
from .json_exporter import export_json
class ExportManager:
    csv = staticmethod(export_csv)
    json = staticmethod(export_json)
