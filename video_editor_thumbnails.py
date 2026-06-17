import os
import sys
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

# ==========================================
# 1. PORTABILITY HELPER (STANDALONE FUNCTION)
# ==========================================
def get_ffmpeg_path():
    """
    Dynamically tracks the location of ffmpeg.exe.
    Works for raw command-line execution and PyInstaller bundles.
    """
    # If the app is running as a PyInstaller bundle, use the temporary _MEIPASS path
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, 'ffmpeg.exe')
    
    # If running as a normal script, look in the local project folder
    return 'ffmpeg.exe'


# ==========================================
# 2. APPLICATION LOGIC AND GUI CLASS
# ==========================================
class VideoThumbnailApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Video Thumbnail & Metadata Editor")
        self.root.geometry("550x380")
        self.root.resizable(False, False)
        
        # Initialize file path variables
        self.video_path = ""
        self.image_path = ""

        # --- GUI WIDGET LAYOUT ---
        
        # Section 1: Video File Selection
        self.video_label = tk.Label(root, text="No Video File Selected", fg="red", wraplength=500, justify="center")
        self.video_label.pack(pady=(20, 5))
        
        self.video_btn = tk.Button(root, text="Select Source MP4 Video", command=self.select_video, width=30)
        self.video_btn.pack(pady=5)
        
        # Section 2: Image Thumbnail Selection
        self.image_label = tk.Label(root, text="No Thumbnail Image Selected", fg="red", wraplength=500, justify="center")
        self.image_label.pack(pady=(15, 5))
        
        self.image_btn = tk.Button(root, text="Select Thumbnail Image (JPG/PNG)", command=self.select_image, width=30)
        self.image_btn.pack(pady=5)
        
        # Divider Line
        separator = tk.Frame(root, height=2, bd=1, relief="sunken")
        separator.pack(fill="x", padx=50, pady=20)
        
        # Section 3: Execution Control Action Button
        self.process_btn = tk.Button(
            root, 
            text="Inject Thumbnail & Generate Video", 
            command=self.process_video, 
            bg="#2ecc71", 
            fg="white", 
            font=("Arial", 11, "bold"),
            height=2,
            width=35
        )
        self.process_btn.pack(pady=10)

    # --- UI INTERACTION METHODS ---
    
    def select_video(self):
        file_path = filedialog.askopenfilename(
            title="Select MP4 Video File",
            filetypes=[("MP4 Video Files", "*.mp4")]
        )
        if file_path:
            self.video_path = file_path
            # Display only the base filename to keep the UI clean
            self.video_label.config(text=f"Selected Video: {os.path.basename(file_path)}", fg="green")

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Thumbnail Image File",
            filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")]
        )
        if file_path:
            self.image_path = file_path
            # Display only the base filename to keep the UI clean
            self.image_label.config(text=f"Selected Image: {os.path.basename(file_path)}", fg="green")

    # --- CORE PROCESSING UTILITY ---

    def process_video(self):
        """
        Gathers UI inputs and triggers FFmpeg via subprocess safely.
        """
        # Form validation checks
        if not self.video_path or not self.image_path:
            messagebox.showwarning("Missing Selections", "Please select both a video file and an image file before processing.")
            return
            
        # 1. Dynamically retrieve the correct path to the ffmpeg binary
        ffmpeg_bin = get_ffmpeg_path()
        
        # 2. Build out safe paths for file naming conventions
        folder = os.path.dirname(self.video_path)
        filename = os.path.basename(self.video_path)
        name, ext = os.path.splitext(filename)
        
        # Appends '_updated' to keep output tracking uniquely isolated
        output_filename = f"{name}_updated{ext}"
        output_path = os.path.join(folder, output_filename)

        try:
            # 3. Build sequential command list using the dynamic path variable
            cmd = [
                ffmpeg_bin,              # Use variable instead of a static string
                "-i", self.video_path,
                "-i", self.image_path,
                "-map", "0:v",
                "-map", "0:a?",
                "-map", "1:v",
                "-c", "copy",            # Direct stream copy prevents re-encoding lag
                "-disposition:v:1", "attached_pic",  # Flags secondary video track stream as image poster
                output_path
            ]
            
            # 4. Safely pass the clean command array straight to Windows native execution env
            subprocess.run(cmd, check=True)
            
            messagebox.showinfo("Success", f"Process complete!\nSaved as:\n{output_filename}")
            
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Execution Error", "FFmpeg processing failed.\nCheck the background console window for details.")
            print(f"FFmpeg tracking error logs: {e}")
        except Exception as e:
            messagebox.showerror("System Error", f"An unexpected crash occurred:\n{e}")


# ==========================================
# 3. APPLICATION ENTRY POINT
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    app = VideoThumbnailApp(root)
    root.mainloop()