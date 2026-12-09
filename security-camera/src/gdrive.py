import logging
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
from app_paths import CONFIG_DIR, SOURCE_DIR


def upload_to_cloud(file_path, file_upload_name, gdrive_folder_id):
    logger = logging.getLogger("security_camera_logger")

    try:
        gauth = GoogleAuth(settings_file=str(CONFIG_DIR / "google_drive" / "settings.yaml"))
        # Existing settings files resolve relative paths from the original launcher directory.
        for key in ("client_config_file", "save_credentials_file"):
            if gauth.settings.get(key):
                gauth.settings[key] = str((SOURCE_DIR / gauth.settings[key]).resolve())
        drive = GoogleDrive(gauth)
        upload_file = file_path
        gfile = drive.CreateFile({"parents": [{"id": gdrive_folder_id}]})
        gfile["title"] = file_upload_name
        gfile.SetContentFile(upload_file)
        gfile.Upload()
    except:
        logger.exception("failed to upload emergency video to gdrive")
        return

    logger.info("uploaded emergency video to gdrive")
