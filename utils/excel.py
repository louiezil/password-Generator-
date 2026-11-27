from openpyxl import Workbook
import logging, string, random
from datetime import datetime
from pathlib import Path


def sheet(password, password_for):
    try:
        wb = Workbook()
        ws = wb.active
        combination = string.ascii_letters
        ws.append(
            [
                f"Password: {password} created On {datetime.now().strftime('%d/%m/%Y, %H:%M')} for [{password_for}]"
            ]
        )

        name = ""
        for i in range(5):
            name += random.choice(combination)

        file_name = f"{name}.xlsx"
        folder_name = "excel"
        file_path = Path.cwd() / folder_name
        file_path.mkdir(exist_ok=True)
        wb.save(file_path / file_name)
        return True
    except Exception as e:
        logging.error(f"error with excel :{e}")
        return False
