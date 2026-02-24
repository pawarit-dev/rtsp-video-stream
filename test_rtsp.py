"""
RTSP Stream Tester and Configuration
ทดสอบการเชื่อมต่อ RTSP streams
"""

import socket
import subprocess
from pathlib import Path


def check_port_open(host: str = "127.0.0.1", port: int = 8554) -> bool:
    """Check if port is open"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except Exception as e:
        print(f"Error checking port: {e}")
        return False


def test_ffmpeg_installed() -> bool:
    """Test if FFmpeg is installed"""
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5)
        return result.returncode == 0
    except Exception as e:
        print(f"FFmpeg not found: {e}")
        return False


def test_mediamtx_installed() -> bool:
    """Test if MediaMTX is installed"""
    try:
        result = subprocess.run(
            ["mediamtx", "--version"], capture_output=True, timeout=5
        )
        return result.returncode == 0 or b"mediamtx" in result.stderr
    except Exception as e:
        print(f"MediaMTX not found: {e}")
        return False


def test_rtsp_stream(stream_url: str, timeout: int = 5) -> bool:
    """Test RTSP stream connectivity"""
    try:
        # Try with ffprobe if available
        result = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=codec_type",
                "-of",
                "csv=p=0",
                stream_url,
            ],
            capture_output=True,
            timeout=timeout,
        )
        return result.returncode == 0
    except Exception as e:
        print(f"Could not test stream: {e}")
        return False


def run_diagnostics():
    """Run all diagnostics"""
    print("=" * 50)
    print("RTSP Stream Diagnostics")
    print("=" * 50)

    # Check FFmpeg
    print("\n1. Checking FFmpeg...")
    if test_ffmpeg_installed():
        print("   ✓ FFmpeg is installed")
    else:
        print("   ✗ FFmpeg is NOT installed")
        print("   Download from: https://ffmpeg.org/download.html")

    # Check MediaMTX
    print("\n2. Checking MediaMTX...")
    if test_mediamtx_installed():
        print("   ✓ MediaMTX is installed")
    else:
        print("   ✗ MediaMTX is NOT installed")
        print("   Download from: https://github.com/bluenviron/mediamtx/releases")

    # Check Python packages
    print("\n3. Checking Python packages...")
    try:
        import yaml

        print("   ✓ PyYAML is installed")
    except ImportError:
        print("   ✗ PyYAML is NOT installed")
        print("   Run: pip install PyYAML")

    # Check video folder
    print("\n4. Checking video folder...")
    video_folder = Path("./videos")
    if video_folder.exists():
        videos = list(video_folder.glob("*.*"))
        video_exts = {".mp4", ".avi", ".mov", ".mkv", ".flv", ".webm"}
        video_files = [v for v in videos if v.suffix.lower() in video_exts]

        if video_files:
            print(f"   ✓ Found {len(video_files)} video file(s)")
            for v in video_files:
                print(f"     - {v.name}")
        else:
            print("   ⚠ No video files found in ./videos")
            print(
                "   Create ./videos folder and add MP4, AVI, MOV, MKV, FLV, or WEBM files"
            )
    else:
        print("   ⚠ ./videos folder not found")
        print("   Run: mkdir videos")

    # Check port
    print("\n5. Checking RTSP port (8554)...")
    if check_port_open():
        print("   ✓ Port 8554 is open")
    else:
        print("   ✗ Port 8554 is NOT open (may be in use)")

    print("\n" + "=" * 50)


def run_manual_test():
    """Manual test of RTSP stream"""
    print("\n" + "=" * 50)
    print("Manual RTSP Stream Test")
    print("=" * 50)

    stream_url = input(
        "Enter RTSP URL (default: rtsp://127.0.0.1:8554/stream1): "
    ).strip()
    if not stream_url:
        stream_url = "rtsp://127.0.0.1:8554/stream1"

    print(f"\nTesting: {stream_url}")
    if test_rtsp_stream(stream_url):
        print("✓ Stream is accessible!")
    else:
        print("✗ Stream is not accessible")
        print("\nTroubleshooting:")
        print("1. Make sure main.py is running")
        print("2. Check that port 8554 is not blocked by firewall")
        print("3. Verify the stream name is correct")


def generate_vlc_playlist():
    """Generate VLC playlist"""
    print("\n" + "=" * 50)
    print("VLC Playlist Generator")
    print("=" * 50)

    streams = []
    print("Enter stream names (one per line, empty to finish):")
    idx = 1
    while True:
        name = input(f"Stream {idx} name: ").strip()
        if not name:
            break
        streams.append(name)
        idx += 1

    if streams:
        # Create M3U playlist
        playlist_path = Path("streams.m3u")
        content = "#EXTM3U\n"
        for stream in streams:
            content += f"\n#EXTINF:-1,{stream}\nrtsp://127.0.0.1:8554/{stream}\n"

        playlist_path.write_text(content)
        print(f"\n✓ Playlist created: {playlist_path}")
        print(f"Open with VLC: File → Open File → {playlist_path}")


if __name__ == "__main__":
    print("Select an option:")
    print("1. Run diagnostics")
    print("2. Manual stream test")
    print("3. Generate VLC playlist")
    print("4. Exit")

    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        run_diagnostics()
    elif choice == "2":
        run_manual_test()
    elif choice == "3":
        generate_vlc_playlist()
    elif choice == "4":
        print("Goodbye!")
    else:
        print("Invalid choice")
