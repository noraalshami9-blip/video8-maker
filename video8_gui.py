import customtkinter as ctk
import tkinter.messagebox as tkmb
import subprocess
import os
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class Video8App:
    def __init__(self):
        self.app = ctk.CTk()
        self.app.title("Video8 Maker - Professional")
        self.app.geometry("900x700")
        
        # Login Screen
        self.login_frame = ctk.CTkFrame(self.app)
        self.login_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.create_login_ui()
    
    def create_login_ui(self):
        # Title
        title = ctk.CTkLabel(self.login_frame, text="🎥 Video8 Maker", font=ctk.CTkFont(size=32, weight="bold"))
        title.pack(pady=40)
        
        subtitle = ctk.CTkLabel(self.login_frame, text="صناعة فيديوهات 8 ثواني احترافية", font=ctk.CTkFont(size=18))
        subtitle.pack(pady=10)
        
        # Login Form
        frame = ctk.CTkFrame(self.login_frame)
        frame.pack(pady=30, padx=40, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="تسجيل الدخول", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        self.username = ctk.CTkEntry(frame, placeholder_text="اسم المستخدم", width=300)
        self.username.pack(pady=12, padx=10)
        
        self.password = ctk.CTkEntry(frame, placeholder_text="كلمة المرور", show="*", width=300)
        self.password.pack(pady=12, padx=10)
        
        login_btn = ctk.CTkButton(frame, text="دخول", width=300, height=40, command=self.login)
        login_btn.pack(pady=20)
        
        # Demo credentials hint
        hint = ctk.CTkLabel(frame, text="جرب: admin / 1234", font=ctk.CTkFont(size=12), text_color="gray")
        hint.pack()
    
    def login(self):
        if self.username.get() == "admin" and self.password.get() == "1234":
            tkmb.showinfo("نجاح", "تم تسجيل الدخول بنجاح!")
            self.login_frame.pack_forget()
            self.create_main_ui()
        else:
            tkmb.showerror("خطأ", "اسم المستخدم أو كلمة المرور غير صحيحة")
    
    def create_main_ui(self):
        main_frame = ctk.CTkFrame(self.app)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        title = ctk.CTkLabel(main_frame, text="🎬 إنشاء فيديو 8 ثواني", font=ctk.CTkFont(size=28, weight="bold"))
        title.pack(pady=20)
        
        # Form fields
        self.text_entry = ctk.CTkEntry(main_frame, placeholder_text="أدخل النص...", width=600, height=40)
        self.text_entry.pack(pady=15)
        self.text_entry.insert(0, "مرحباً بالعالم! 🚀")
        
        self.image_entry = ctk.CTkEntry(main_frame, placeholder_text="مسار الصورة (اختياري)", width=600)
        self.image_entry.pack(pady=10)
        
        self.music_entry = ctk.CTkEntry(main_frame, placeholder_text="مسار الموسيقى (اختياري)", width=600)
        self.music_entry.pack(pady=10)
        
        # Buttons
        btn_frame = ctk.CTkFrame(main_frame)
        btn_frame.pack(pady=30)
        
        create_btn = ctk.CTkButton(btn_frame, text="إنشاء الفيديو الآن", width=250, height=50, 
                                  font=ctk.CTkFont(size=16, weight="bold"), command=self.create_video)
        create_btn.pack(side="left", padx=10)
        
        clear_btn = ctk.CTkButton(btn_frame, text="مسح", width=150, height=50, 
                                 fg_color="transparent", border_width=2, command=self.clear_fields)
        clear_btn.pack(side="left", padx=10)
    
    def create_video(self):
        text = self.text_entry.get()
        image = self.image_entry.get() if self.image_entry.get() else None
        music = self.music_entry.get() if self.music_entry.get() else None
        
        try:
            duration = 8
            width, height = 1080, 1920
            output = "output_8s.mp4"
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            final_output = f"{output.rsplit('.', 1)[0]}_{timestamp}.mp4"
            
            if image and os.path.exists(image):
                cmd = f'''ffmpeg -y -loop 1 -i "{image}" -t {duration} \
                -vf "scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,drawtext=text='{text}':fontcolor=white:fontsize=60:box=1:boxcolor=black@0.5:x=(w-text_w)/2:y=(h-text_h)/2" \
                -c:v libx264 -crf 23 -preset medium -c:a aac "{final_output}"'''
            else:
                cmd = f'''ffmpeg -y -f lavfi -i color=black:s={width}x{height}:d={duration} \
                -vf "drawtext=text='{text}':fontcolor=white:fontsize=70:box=1:boxcolor=black@0.6:x=(w-text_w)/2:y=(h-text_h)/2" \
                -c:v libx264 -crf 23 -preset medium "{final_output}"'''
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                tkmb.showinfo("نجاح", f"تم إنشاء الفيديو!\n{final_output}")
            else:
                tkmb.showerror("خطأ", result.stderr[:300])
        except Exception as e:
            tkmb.showerror("خطأ", str(e))
    
    def clear_fields(self):
        self.text_entry.delete(0, "end")
        self.image_entry.delete(0, "end")
        self.music_entry.delete(0, "end")
        self.text_entry.insert(0, "مرحباً بالعالم! 🚀")

if __name__ == "__main__":
    app = Video8App()
    app.app.mainloop()