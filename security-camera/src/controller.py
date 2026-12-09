import cv2
import time
import logging
import gdrive
from threading import Event, Thread
from camera import Camera
from notifications import NotificationSender
from stats_data_manager import StatsDataManager
from controller_settings_manager import ControllerSettingsManager


class Controller:
    """
    Class responsible for controlling the camera, surveillance logic.
    """

    def __init__(self):
        # logging
        self.__logger = logging.getLogger("security_camera_logger")

        # user's config
        self.emergency_recording_length = None
        self.standard_recording_length = None
        self.emergency_buff_length = None
        self.refresh_time = None
        self.detection_sensitivity = None
        self.max_detection_sensitivity = None
        self.min_motion_rectangle_area = None
        self.fps = None
        self.camera_number = None
        self.send_system_notifications = None
        self.min_delay_between_system_notifications = None
        self.send_email_notifications = None
        self.min_delay_between_email_notifications = None
        self.email_recipient = None
        self.upload_to_gdrive = None
        self.save_recordings_locally = None
        self.gdrive_folder_id = None
        self.disable_preview = None
        self.recording_mode = None

        # other
        self.no_emergency_recording_frames = None
        self.no_standard_recording_frames = None
        self.no_emergency_buff_frames = None
        self.cam = None
        self.surveillance_running = False
        self.notification_sender = NotificationSender()
        self.__stats_data_manager = None
        self.controller_settings_manager = ControllerSettingsManager("../config/controller_settings.json")
        self.collect_stats = False

        # loading settings from json
        self.controller_settings_manager.load_settings(self)
        self.update_parameters()

    def update_parameters(self):
        cam = self.cam
        if cam is not None:
            cam.emergency_buff_size = self.emergency_buff_length * self.fps
            cam.detection_sensitivity = self.detection_sensitivity
            cam.max_detection_sensitivity = self.max_detection_sensitivity
            cam.min_motion_contour_area = self.min_motion_rectangle_area
            cam.standard_recording_fps = cam.emergency_recording_fps = self.fps
            cam.camera_number = self.camera_number

        self.no_emergency_recording_frames = self.emergency_recording_length * self.fps
        self.no_standard_recording_frames = self.standard_recording_length * self.fps
        self.no_emergency_buff_frames = self.emergency_buff_length * self.fps

    def start_surveillance(self, stop_requested=None):
        """
        Opens the camera and starts surveillance.
        :return: None
        """

        if stop_requested is None:
            stop_requested = Event()
        if stop_requested.is_set():
            return

        self.surveillance_running = True
        try:
            if self.collect_stats:
                self.__stats_data_manager = StatsDataManager("../data/stats.sqlite")
                self.__stats_data_manager.insert_surveillance_log("ON")

            while not stop_requested.is_set():
                self.cam = Camera(emergency_buff_size=self.no_emergency_buff_frames,
                                  detection_sensitivity=self.detection_sensitivity,
                                  max_detection_sensitivity=self.max_detection_sensitivity,
                                  min_motion_contour_area=self.min_motion_rectangle_area,
                                  fps=self.fps,
                                  camera_number=self.camera_number,
                                  recording_mode=self.recording_mode)
                if self.cam.validate_capture():
                    self._monitor_camera(stop_requested)
                    return

                self.__logger.warning("failed to open input stream")
                cam, self.cam = self.cam, None
                cam.destroy()
                stop_requested.wait(0.005)
        finally:
            self.surveillance_running = False
            cam, self.cam = self.cam, None
            try:
                if cam is not None:
                    cam.destroy()
            finally:
                stats, self.__stats_data_manager = self.__stats_data_manager, None
                if stats is not None:
                    try:
                        stats.insert_surveillance_log("OFF")
                    finally:
                        stats.close_connection()

    def _monitor_camera(self, stop_requested):
        emergency_recording_loaded_frames = 0
        standard_recording_loaded_frames = 0
        last_system_notification_time = None
        last_email_notification_time = None

        while not stop_requested.is_set():
            self.cam.refresh_frame()
            if stop_requested.is_set():
                break

            '''standard recording'''
            # refresh frame and save it to standard recording
            if self.save_recordings_locally:
                self.cam.write_standard_recording_frame()
                standard_recording_loaded_frames += 1

                # check if standard recording should end
                if standard_recording_loaded_frames >= self.no_standard_recording_frames:
                    self.cam.stop_standard_recording()
                    standard_recording_loaded_frames = 0

            '''emergency recording'''
            # check if emergency recording should start
            if not self.cam.emergency_recording_started:
                if self.cam.search_for_motion() and not stop_requested.is_set():
                    self.__logger.info("motion detected")

                    if self.save_recordings_locally:
                        self.cam.save_emergency_recording_frame()

                    if self.collect_stats:
                        self.__stats_data_manager.insert_motion_detection_data()

                    if self.send_system_notifications and (last_system_notification_time is None or
                                                           time.time() - last_system_notification_time >
                                                           self.min_delay_between_system_notifications):
                        last_system_notification_time = time.time()

                        self.cam.save_frame_to_img(self.notification_sender.tmp_img_path + ".jpg")

                        system_notification_thread = Thread(target=self.notification_sender.send_system_notification,
                                                            args=[self.notification_sender.tmp_img_path + ".jpg",
                                                                  "Security Camera", "Motion detected!"])

                        system_notification_thread.start()
                        self.__logger.info("system notification thread started")

                        if self.collect_stats:
                            self.__stats_data_manager.insert_notifications_log("system")

                    if self.send_email_notifications and (last_email_notification_time is None or
                                                          time.time() - last_email_notification_time >
                                                          self.min_delay_between_email_notifications):
                        last_email_notification_time = time.time()

                        email_notification_thread = Thread(target=self.notification_sender.send_email_notification,
                                                           args=[self.email_recipient, "motion detected!",
                                                                 "check recordings",
                                                                 self.notification_sender.tmp_img_path])

                        email_notification_thread.start()
                        self.__logger.info("email notification thread started")

                        if self.collect_stats:
                            self.__stats_data_manager.insert_notifications_log("email")

            # check if emergency recording should end
            elif self.save_recordings_locally and \
                    emergency_recording_loaded_frames >= self.no_emergency_recording_frames:
                file_path = self.cam.stop_emergency_recording()
                emergency_recording_loaded_frames = 0

                if self.upload_to_gdrive and file_path is not None:
                    gdrive_upload_thread = Thread(target=gdrive.upload_to_cloud,
                                                  args=[file_path, (file_path.split("/"))[-1], self.gdrive_folder_id])

                    gdrive_upload_thread.start()
                    self.__logger.info("gdrive thread started")

            # save frame to emergency recording
            elif self.save_recordings_locally:
                self.cam.save_emergency_recording_frame()
                emergency_recording_loaded_frames += 1

            # delay
            if cv2.waitKey(max(1, self.refresh_time or 0)) == ord("q"):
                return
