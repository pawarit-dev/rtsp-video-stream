"""
Advanced Video to RTSP Converter with Custom Settings
ตัวอย่างการใช้งาน main.py กับตั้งค่าเพิ่มเติม
"""

import logging
import subprocess
from pathlib import Path

from main import VideoToRTSP

logger = logging.getLogger(__name__)


class AdvancedVideoRTSP(VideoToRTSP):
    """Extended VideoToRTSP with custom FFmpeg settings"""

    def __init__(
        self,
        video_folder: str = "./videos",
        rtsp_port: int = 8554,
        mediamtx_config: str = "./mediamtx.yml",
        bitrate: str = "5000k",  # เช่น "5000k", "10000k"
        preset: str = "fast",  # fast, medium, slow
        resolution: str = None,
    ):  # เช่น "1280x720"
        """
        Args:
            video_folder: โฟลเดอร์วิดีโอ
            rtsp_port: RTSP port
            bitrate: Bitrate ของวิดีโอ (default: 5000k)
            preset: Encoding preset (fast/medium/slow)
            resolution: Resolution เช่น 1280x720 (None = ไม่เปลี่ยน)
        """
        super().__init__(video_folder, rtsp_port, mediamtx_config)
        self.bitrate = bitrate
        self.preset = preset
        self.resolution = resolution

    def stream_video_with_ffmpeg(self, video_path: Path, stream_name: str) -> None:
        """
        Stream video with custom settings
        """
        rtsp_url = f"rtsp://127.0.0.1:{self.rtsp_port}/{stream_name}"

        # Build FFmpeg command
        ffmpeg_cmd = [
            "ffmpeg",
            "-re",
            "-i",
            str(video_path),
            "-c:v",
            "libx264",
            "-preset",
            self.preset,
            "-tune",
            "zerolatency",
            "-b:v",
            self.bitrate,  # ตั้งค่า bitrate
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-f",
            "rtsp",
            rtsp_url,
        ]

        # Add resolution filter if specified
        if self.resolution:
            ffmpeg_cmd.insert(-2, "-vf")
            ffmpeg_cmd.insert(-1, f"scale={self.resolution}")

        try:
            logger.info(f"Starting: {stream_name}")
            logger.info(f"Settings: {self.bitrate}, preset={self.preset}")
            if self.resolution:
                logger.info(f"Resolution: {self.resolution}")

            process = subprocess.Popen(
                ffmpeg_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE
            )
            self.ffmpeg_processes[stream_name] = process

            stdout, stderr = process.communicate()
            if process.returncode != 0:
                logger.error(f"Error: {stderr.decode()}")

        except Exception as e:
            logger.error(f"Error streaming {stream_name}: {str(e)}")


# ตัวอย่างการใช้
if __name__ == "__main__":
    # ตัวอย่าง 1: ตั้งค่า Bitrate สูง
    print("=== ตัวอย่าง 1: High Quality ===")
    converter_hq = AdvancedVideoRTSP(
        video_folder="./videos",
        rtsp_port=8554,
        bitrate="10000k",
        preset="medium",
        resolution="1920x1080",
    )
    # converter_hq.run()

    # ตัวอย่าง 2: ตั้งค่า Low Latency
    print("\n=== ตัวอย่าง 2: Low Latency ===")
    converter_ll = AdvancedVideoRTSP(
        video_folder="./videos",
        rtsp_port=8554,
        bitrate="3000k",
        preset="veryfast",
        resolution="1280x720",
    )
    # converter_ll.run()

    # ตัวอย่าง 3: Normal
    print("\n=== ตัวอย่าง 3: Normal ===")
    converter_normal = AdvancedVideoRTSP(
        video_folder="./videos", rtsp_port=8554, bitrate="5000k", preset="fast"
    )
    # converter_normal.run()

    # เลือกอันที่ต้องการรัน
    converter_normal.run()
