import logging
from datetime import date
from app_paths import DATA_DIR, LOGS_DIR, RECORDINGS_DIR, TEMP_DIR


def main():
    try:
        import tkinter
    except ImportError as error:
        raise SystemExit("Tkinter is required. Install Tcl/Tk support for this Python interpreter "
                         "(python3-tk on Ubuntu/Debian), then run python -m tkinter to verify it.") from error

    from gui import SecurityCameraApp

    for folder in (LOGS_DIR, DATA_DIR, TEMP_DIR, RECORDINGS_DIR / "standard", RECORDINGS_DIR / "emergency"):
        folder.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(filename=LOGS_DIR / f"{date.today():%d-%m-%Y}.log",
                        level=logging.DEBUG,
                        format="[%(asctime)s]:[%(levelname)s]:[%(module)s]:%(message)s")
    logger = logging.getLogger("security_camera_logger")
    logger.info("security camera started")

    try:
        app = SecurityCameraApp()
    except tkinter.TclError as error:
        raise SystemExit(f"Could not start the Tkinter window.\n{error}") from error
    app.mainloop()


if __name__ == "__main__":
    main()
