import subprocess
import os

# Source images:
DAGGER_SRC = "/public/assets/aistudio/Gemini_Generated_Image_nefnt9nefnt9nefn_1__d8be1d1f.jpg"
WIZARD_SRC = "/public/assets/aistudio/Gemini_Generated_Image_tj5irftj5irftj5i_1__280d1625.jpg"
OUT_DIR = "/public/assets/aistudio"

# Clean dark background to transparent PNG with ImageMagick
# We can use -fuzz <percent>% -transparent <color> or -floodfill
# Background colors:
# Dagger: #081828 (navy dark)
# Wizard: #0f1f38 (navy dark)

def extract_and_clean(src, crop_geom, out_name, fuzz="18%", bg_col="#081828", canvas_size=None, gravity="South"):
    out_path = os.path.join(OUT_DIR, out_name)
    temp_crop = f"/tmp/crop_{out_name}"
    
    # Step 1: Crop
    subprocess.check_call([
        "convert", src,
        "-crop", crop_geom,
        "+repage",
        temp_crop
    ])
    
    # Step 2: Floodfill transparent from borders with fuzz
    # Using floodfill from corners ensures interior dark colors on clothing are not wiped out!
    cleaned = f"/tmp/cleaned_{out_name}"
    subprocess.check_call([
        "convert", temp_crop,
        "-fuzz", fuzz,
        "-fill", "none",
        "-draw", f"matte 0,0 floodfill",
        "-draw", f"matte 0,%[fx:h-1] floodfill",
        "-draw", f"matte %[fx:w-1],0 floodfill",
        "-draw", f"matte %[fx:w-1],%[fx:h-1] floodfill",
        cleaned
    ])
    
    # Step 3: Trim slight transparent borders
    trimmed = f"/tmp/trimmed_{out_name}"
    subprocess.check_call([
        "convert", cleaned,
        "-trim", "+repage",
        trimmed
    ])
    
    # Step 4: If canvas size specified (e.g. 280x310), place onto transparent canvas
    if canvas_size:
        subprocess.check_call([
            "convert",
            "-size", canvas_size, "xc:none",
            trimmed,
            "-gravity", gravity,
            "-geometry", "+0+9", # 9px padding from bottom matching warrior
            "-composite",
            out_path
        ])
    else:
        subprocess.check_call(["cp", trimmed, out_path])
        
    print(f"Generated {out_path}")

print("Helper ready")
