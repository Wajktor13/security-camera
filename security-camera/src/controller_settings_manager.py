import logging
from json import JSONDecodeError, dump, load
from pathlib import Path


DEFAULT_SETTINGS = {
    "emergency_recording_length": 15.0,
    "standard_recording_length": 210.0,
    "emergency_buff_length": 5.0,
    "refresh_time": 10,
    "detection_sensitivity": 15.0,
    "max_detection_sensitivity": 15,
    "min_motion_rectangle_area": 100.0,
    "fps": 24.0,
    "camera_number": 0,
    "send_system_notifications": True,
    "min_delay_between_system_notifications": 60.0,
    "send_email_notifications": False,
    "min_delay_between_email_notifications": 300.0,
    "email_recipient": "",
    "upload_to_gdrive": False,
    "gdrive_folder_id": "",
    "save_recordings_locally": True,
    "disable_preview": False,
    "recording_mode": "Standard",
}


class ControllerSettingsManager:
    """Load and save the user's settings as JSON."""

    def __init__(self, settings_file_path):
        self.__logger = logging.getLogger("security_camera_logger")
        self.settings_file_path = Path(settings_file_path)

    def load_settings(self, controller):
        try:
            with self.settings_file_path.open(encoding="utf-8") as settings_file:
                settings_data = load(settings_file)
        except (OSError, JSONDecodeError, UnicodeError) as error:
            self.__logger.warning("using default settings because %s could not be read (%s)",
                                  self.settings_file_path, error)
            settings_data = {}

        if not isinstance(settings_data, dict):
            self.__logger.warning("using default settings because the settings file must contain a JSON object")
            settings_data = {}

        for name, default in DEFAULT_SETTINGS.items():
            value = settings_data.get(name, default)
            valid_types = (int, float) if type(default) is float else (type(default),)
            if type(value) not in valid_types:
                self.__logger.warning("using default value for invalid setting %s", name)
                value = default
            setattr(controller, name, value)

    def save_settings(self, controller):
        settings_data = {name: getattr(controller, name) for name in DEFAULT_SETTINGS}
        self.settings_file_path.parent.mkdir(parents=True, exist_ok=True)
        with self.settings_file_path.open("w", encoding="utf-8") as settings_file:
            dump(settings_data, settings_file)
