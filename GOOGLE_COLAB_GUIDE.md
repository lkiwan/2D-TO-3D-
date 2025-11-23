# Google Colab Guide - Hunyuan3D-2 (FREE GPU!)

This guide will help you use Google Colab's FREE GPU to generate 3D models from images or text.

## Why Google Colab?

- **FREE GPU access** (no credit card needed!)
- **No installation** on your computer
- **Fast generation**: 2-5 minutes instead of 15-30 minutes
- **Works on any computer** (Windows, Mac, Linux)

---

## Step-by-Step Instructions

### Step 1: Upload the Notebook

1. **Find the notebook file:**
   - Location: `C:\Users\arhou\OneDrive\Bureau\projet omar\3d\Hunyuan3D_Colab.ipynb`
   - It's in the same folder as this guide

2. **Go to Google Colab:**
   - Open: https://colab.research.google.com/
   - Sign in with your Google account (Gmail)

3. **Upload the notebook:**
   - Click: **File → Upload notebook**
   - Click: **Choose file**
   - Select: `Hunyuan3D_Colab.ipynb`
   - Click: **Upload**

### Step 2: Enable FREE GPU

**IMPORTANT:** You must do this before running anything!

1. In the top menu, click: **Runtime**
2. Click: **Change runtime type**
3. Under "Hardware accelerator", select: **T4 GPU**
4. Click: **Save**

You should see "T4" in the top-right corner now.

### Step 3: Run the Notebook

The notebook has 3 options. Choose ONE:

#### Option A: Text to 3D (FASTEST - Good for Testing!)

**What it does:** Generates a 3D model from text description

**Steps:**
1. Run Cell 1: Check GPU ✓
2. Run Cell 2: Install Hunyuan3D (wait 2-3 min)
3. Run Cell 3: Import libraries
4. Run Cell 4 (Option A):
   - Edit the prompt: `"a red sports car"` → change to whatever you want!
   - Run the cell
   - Wait 1-3 minutes
   - File downloads automatically!

**Examples to try:**
- `"a wooden chair"`
- `"a blue vase"`
- `"a cartoon cat"`
- `"a medieval castle tower"`

#### Option B: Image to 3D (Geometry Only)

**What it does:** Converts your image to 3D without texture (faster)

**Steps:**
1. Run Cells 1-3 (as above)
2. Run Cell 5 (Option B):
   - Click "Choose Files" and upload your image
   - Wait for processing (1-3 minutes)
   - Download happens automatically!

#### Option C: Image to 3D (With Texture - BEST QUALITY!)

**What it does:** Converts your image to 3D with high-quality texture

**Steps:**
1. Run Cells 1-3 (as above)
2. Run Cell 6 (Option C):
   - Click "Choose Files" and upload your image
   - Wait for processing (3-5 minutes)
   - Download happens automatically!

---

## How to Run a Cell

1. Click on the cell (you'll see a play button ▶ on the left)
2. Click the play button ▶
3. Wait for it to finish (checkmark ✓ appears)
4. Move to next cell

**OR** use keyboard: Press `Shift + Enter` to run cell and move to next one

---

## Viewing Your 3D Model

After the file downloads (check your Downloads folder):

### Method 1: Online Viewer (Easiest!)

1. Go to: https://gltf-viewer.donmccurdy.com/
2. Drag and drop your `.glb` file onto the page
3. Use mouse to rotate and zoom!

### Method 2: Blender (Professional)

1. Download Blender: https://www.blender.org/
2. Open Blender
3. File → Import → glTF 2.0 (.glb/.gltf)
4. Select your file

---

## Tips for Best Results

### For Text-to-3D:
- Be specific: "a red sports car" is better than "car"
- Keep it simple: Single objects work best
- Try different prompts if first result isn't perfect

### For Image-to-3D:
- **Image quality matters:**
  - Clear, well-lit photos
  - Simple or white background
  - Subject centered in frame

- **Image size:**
  - Best: 512x512 or 1024x1024 pixels
  - Format: JPG or PNG

- **What works best:**
  - Single objects (statues, toys, products)
  - Clear shapes
  - Good contrast

---

## Troubleshooting

### "No GPU available" error:
- Go to: Runtime → Change runtime type → T4 GPU → Save
- Restart the notebook

### "Disconnected" or "Session crashed":
- This happens with free Colab after ~1 hour of inactivity
- Just reconnect and run cells again
- Your work is saved!

### Cell is running forever:
- Free Colab can be slow during peak hours
- Wait a bit longer (5-10 minutes max)
- If stuck, click the stop button ⏹ and run again

### "Quota exceeded":
- Free Colab has daily limits
- Try again tomorrow
- Or upgrade to Colab Pro ($10/month) for more GPU time

### Download doesn't start:
- Check if pop-ups are blocked in your browser
- Allow pop-ups from colab.research.google.com
- Try running the cell again

---

## Time Estimates (with FREE GPU)

| Task | Time |
|------|------|
| Installation (first time only) | 2-3 minutes |
| Text to 3D | 1-3 minutes |
| Image to 3D (geometry) | 1-3 minutes |
| Image to 3D (with texture) | 3-5 minutes |

**Total for first run:** ~5-8 minutes (including installation)
**Subsequent runs:** 1-5 minutes each

---

## Cost

**100% FREE!**

Google Colab provides free GPU access. No credit card required.

Limits:
- Session timeout after 12 hours
- GPU usage limits (generous for casual use)
- Can reconnect anytime!

---

## Need Help?

1. **Check the notebook:** Each cell has explanations
2. **Read error messages:** They usually tell you what's wrong
3. **Try again:** Sometimes just re-running the cell works
4. **Check GPU is enabled:** Runtime → Change runtime type → T4 GPU

---

## What's Next?

Once you're comfortable:
- Try different prompts and images
- Experiment with the settings
- Import your 3D models into:
  - Unity (game development)
  - Unreal Engine (games/visualization)
  - Blender (3D editing)
  - AR apps (augmented reality)

Enjoy creating 3D models! 🎨🚀
