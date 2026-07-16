import subprocess
import os
from datetime import datetime

def run_ffmpeg(cmd):
    print("جاري التنفيذ...")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ تم إنشاء الفيديو بنجاح!")
    else:
        print("❌ خطأ:", result.stderr)

def create_8s_video(text="", image_path=None, output="output_8s.mp4", bg_color="black", music=None):
    duration = 8
    width = 1080
    height = 1920
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    final_output = f"{output.rsplit('.', 1)[0]}_{timestamp}.mp4"
    
    if image_path and os.path.exists(image_path):
        cmd = f'''ffmpeg -y -loop 1 -i "{image_path}" -t {duration} \
        -vf "scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color={bg_color},\
        drawtext=text='{text}':fontcolor=white:fontsize=60:box=1:boxcolor=black@0.5:boxborderw=10:x=(w-text_w)/2:y=(h-text_h)/2" \
        -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k \
        -movflags +faststart "{final_output}"'''
    else:
        cmd = f'''ffmpeg -y -f lavfi -i color=c={bg_color}:s={width}x{height}:d={duration} \
        -vf "drawtext=text='{text}':fontcolor=white:fontsize=70:box=1:boxcolor=black@0.6:boxborderw=20:x=(w-text_w)/2:y=(h-text_h)/2" \
        -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p \
        -movflags +faststart "{final_output}"'''
    
    if music and os.path.exists(music):
        temp = final_output.replace(".mp4", "_temp.mp4")
        os.rename(final_output, temp)
        cmd = f'''ffmpeg -y -i "{temp}" -i "{music}" -t {duration} \
        -c:v copy -c:a aac -map 0:v:0 -map 1:a:0 -shortest "{final_output}"'''
        run_ffmpeg(cmd)
        os.remove(temp)
        return final_output
    
    run_ffmpeg(cmd)
    return final_output

if __name__ == "__main__":
    print("🎥 Video8 Maker - صناعة فيديوهات 8 ثواني")
    print("="*50)
    
    text = input("أدخل النص الذي تريده في الفيديو (أو اتركه فارغ): ") or "مرحباً بالعالم! 🚀"
    image = input("مسار الصورة (اختياري): ") or None
    music = input("مسار الموسيقى/الصوت (اختياري): ") or None
    
    video = create_8s_video(text=text, image_path=image, music=music)
    print(f"\n✅ الفيديو جاهز: {video}")