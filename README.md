# Video to RTSP Converter
แปลงวิดีโอในโฟลเดอร์เป็น RTSP streams โดยใช้ FFmpeg และ MediaMTX

## ความต้องการ (Requirements)

### 1. FFmpeg
- **Windows**: ดาวน์โหลดจาก https://ffmpeg.org/download.html
  - เพิ่ม FFmpeg ลงใน PATH

### 2. MediaMTX
- ดาวน์โหลดจาก https://github.com/bluenviron/mediamtx/releases
- **Windows**: ใช้ mediamtx.exe
- เพิ่มลงใน PATH หรือวางในโฟลเดอร์เดียวกับ main.py

### 3. Python Dependencies
```bash
pip install -r requirements.txt
```

## วิธีใช้

### 1. เตรียมวิดีโอ
สร้างโฟลเดอร์ชื่อ `videos` และวางไฟล์วิดีโอลงไป:
```
project-folder/
├── main.py
├── requirements.txt
└── videos/
    ├── video1.mp4
    ├── video2.avi
    └── video3.mkv
```

### 2. รันโปรแกรม
```bash
python main.py
```

### 3. เข้าถึง RTSP Streams
```
rtsp://127.0.0.1:8554/video1
rtsp://127.0.0.1:8554/video2
rtsp://127.0.0.1:8554/video3
```

## ตัวอย่างการใช้ VLC
```
File → Open Network Stream
rtsp://127.0.0.1:8554/video1
```

## การตั้งค่า

### เปลี่ยน Port
แก้ไขใน `main.py`:
```python
RTSP_PORT = 8554  # เปลี่ยนเลขที่นี่
```

### เปลี่ยนโฟลเดอร์วิดีโอ
แก้ไขใน `main.py`:
```python
VIDEO_FOLDER = "./videos"  # เปลี่ยนเป็นโฟลเดอร์อื่น
```

### ปรับตั้งค่า FFmpeg
แก้ไขใน `stream_video_with_ffmpeg` method:
```python
'-preset', 'veryfast',  # ขึ้นขึ้นไปเป็น 'fast' หรือ 'medium' สำหรับคุณภาพที่ดีขึ้น
```

## สูตรตั้งค่า FFmpeg

| ตั้งค่า | ความหมาย |
|--------|---------|
| `veryfast` | เร็วที่สุด, คุณภาพน้อย |
| `fast` | เร็ว, คุณภาพกลาง |
| `medium` | ปกติ, คุณภาพดี |
| `slow` | ช้า, คุณภาพสูง |

## Codec Options

### วิดีโอ
- `libx264` - H.264 (สำหรับความเข้ากันได้สูง)
- `libx265` - H.265/HEVC (ประหยัดแบนวิดท์มากขึ้น)

### เสียง
- `aac` - AAC codec
- `libmp3lame` - MP3 codec

## Troubleshooting

### "FFmpeg not found"
- ติดตั้ง FFmpeg
- เพิ่ม FFmpeg ลงใน PATH environment variable

### "MediaMTX not found"
- ติดตั้ง MediaMTX
- เพิ่มลงใน PATH หรือวางไฟล์ในโฟลเดอร์เดียวกัน

### RTSP Connection Failed
- ตรวจสอบ port 8554 ไม่ถูกใช้โดยโปรแกรมอื่น
- ปิด Firewall ชั่วคราว
- ใช้ localhost แทน 127.0.0.1

### Video Not Playing
- ตรวจสอบฟอร์แมตวิดีโอที่รองรับ (MP4, AVI, MOV, MKV)
- ดูขนาดและ codec ของวิดีโอ

## หมายเหตุ

- โปรแกรมจะอ่านไฟล์วิดีโอด้วยความเร็วเดิม (native frame rate)
- ใช้ preset `veryfast` สำหรับ CPU ต่ำ
- แต่ละวิดีโอจะทำงานเป็น thread แยก

## License
MIT
