import os
import subprocess

pngs = sorted([os.path.join("catalogue_graphes", f) for f in os.listdir("catalogue_graphes") if f.endswith(".png")])
os.makedirs("tree_output", exist_ok=True)

if not pngs:
    print("No PNGs found in catalogue_graphes/. Run render_creatures.py first.")
else:
    cmd = ["montage"] + pngs + ["-tile", "6x", "-geometry", "+4+4", "tree_output/catalogue_all.png"]
    try:
        subprocess.run(cmd, check=True)
        print("✅ Assembled grid: tree_output/catalogue_all.png")
    except Exception as e:
        print("⚠️ Montage failed. Ensure ImageMagick is installed. Error:", e)
