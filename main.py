"""
Video to RTSP Converter using FFmpeg
แปลงวิดีโอในโฟลเดอร์เป็น RTSP streams โดยใช้ FFmpeg เท่านั้น
ไม่ต้องติดตั้ง MediaMTX
"""

import logging
import subprocess
import time
from pathlib import Path
from typing import List

# Setup logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class VideoToRTSP:
    def __init__(
        self,
        video_folder: str = "./videos",
        rtsp_port: int = 8554,
    ):
        """
        Initialize Video to RTSP converter

        Args:
            video_folder: Folder containing videos
            rtsp_port: RTSP port (default: 8554)
        """
        self.video_folder = Path(video_folder)
        self.rtsp_port = rtsp_port
        self.ffmpeg_processes = {}
        self.video_folder.mkdir(parents=True, exist_ok=True)

    def get_video_files(self) -> List[Path]:
        """Get all video files from folder"""
        video_extensions = {
            ".mp4",
            ".avi",
            ".mov",
            ".mkv",
            ".flv",
            ".wmv",
            ".webm",
            ".m4v",
        }
        videos = []

        for file in self.video_folder.iterdir():
            if file.suffix.lower() in video_extensions:
                videos.append(file)
                logger.info(f"Found video: {file.name}")

        return videos

    def check_ffmpeg_installed(self) -> bool:
        """Check if FFmpeg is installed"""
        try:
            subprocess.run(
                ["ffmpeg", "-version"],
                capture_output=True,
                timeout=5,
            )
            return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False

    def stream_video_with_ffmpeg(self, video_path: Path, stream_name: str) -> None:
        """
        Stream video using FFmpeg to RTSP server
        Uses HLS as intermediate to allow proper RTSP streaming
        """
        rtsp_url = f"rtsp://127.0.0.1:{self.rtsp_port}/{stream_name}"

        # Use copy codecs for faster transcoding
        ffmpeg_cmd = [
            "ffmpeg",
            "-re",  # Read input at native frame rate
            "-i",
            str(video_path),
            "-c:v",
            "copy",  # Copy video codec without re-encoding
            "-c:a",
            "copy",  # Copy audio codec without re-encoding
            "-f",
            "rtsp",  # Output format
            "-rtsp_transport",
            "tcp",  # Use TCP transport
            rtsp_url,
        ]

        try:
            logger.info(f"Starting stream: {stream_name} ({video_path.name})")
            logger.info(f"RTSP URL: {rtsp_url}")

            process = subprocess.Popen(
                ffmpeg_cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW
                if hasattr(subprocess, "CREATE_NO_WINDOW")
                else 0,
            )
            self.ffmpeg_processes[stream_name] = process
            logger.info(f"Stream started successfully (PID: {process.pid})")

        except Exception as e:
            logger.error(f"Error streaming {stream_name}: {str(e)}")

    def start_streaming(self, videos: List[Path], loop: bool = False) -> None:
        """
        Start streaming all videos directly without threading
        """
        for video in videos:
            stream_name = video.stem
            self.stream_video_with_ffmpeg(video, stream_name)
            time.sleep(0.5)  # Stagger start times

    def stop_all(self) -> None:
        """Stop all FFmpeg processes"""
        for stream_name, process in self.ffmpeg_processes.items():
            try:
                process.terminate()
                logger.info(f"Stopped stream: {stream_name}")
            except Exception as e:
                logger.error(f"Error stopping {stream_name}: {str(e)}")

    def run(self) -> None:
        """
        Main run method
        """
        try:
            # Check FFmpeg
            if not self.check_ffmpeg_installed():
                logger.error("FFmpeg not found!")
                logger.error(
                    "Please install FFmpeg from: https://ffmpeg.org/download.html"
                )
                logger.error("Then add it to your PATH environment variable")
                return

            # Get videos
            videos = self.get_video_files()
            if not videos:
                logger.warning(f"No video files found in {self.video_folder}")
                logger.info(
                    f"Please add video files to: {self.video_folder.absolute()}"
                )
                return

            logger.info(f"Found {len(videos)} video(s)")
            logger.info("=" * 50)

            # Start streaming
            self.start_streaming(videos)

            # Keep running
            try:
                logger.info("Streaming... (Press Ctrl+C to stop)")
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                logger.info("\nShutting down...")
                self.stop_all()

        except Exception as e:
            logger.error(f"Error in run: {str(e)}")
            raise


def main():
    """Main entry point"""

    # Configuration
    VIDEO_FOLDER = "./videos"  # เปลี่ยนเป็นโฟลเดอร์วิดีโอของคุณ
    RTSP_PORT = 8554

    # Create converter
    converter = VideoToRTSP(video_folder=VIDEO_FOLDER, rtsp_port=RTSP_PORT)

    # Run
    converter.run()


if __name__ == "__main__":
    main()
