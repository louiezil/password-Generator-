from utils.password_generator import generator
from utils.excel import sheet
import logging
from utils.logs_config import logs


def main():
    logs()
    password, password_for = generator()
    if not password or not password_for:
        logging.error("No password Was Generated...")
        return False
    print(password, password_for)
    saved = sheet(password, password_for)
    if not saved:
        logging.error("error Saving password")
        return False
    logging.info("Password Created Success..")
    return True


if __name__ == "__main__":
    main()
