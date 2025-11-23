# Quick Start Guide - Hunyuan3D-2

Get started with image-to-3D conversion in just a few minutes!

## Prerequisites

Before you begin, make sure you have:
- Python 3.8 or higher installed
- Git installed
- A CUDA-capable GPU (recommended) or CPU
- At least 10GB of free disk space

## Installation (Automated)

### On Linux/Mac:

```bash
chmod +x install.sh
./install.sh
```

### On Windows:

```cmd
install.bat
```

## Installation (Manual)

If the automated installation doesn't work, follow these steps:

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Clone and Install Hunyuan3D-2

```bash
git clone https://huggingface.co/tencent/Hunyuan3D-2
cd Hunyuan3D-2
pip install -r requirements.txt
pip install -e .
cd ..
```

### 3. (Optional) Install Texture Components

For high-quality texture generation:

```bash
cd Hunyuan3D-2/hy3dgen/texgen/custom_rasterizer
python3 setup.py install

cd ../differentiable_renderer
bash compile_mesh_painter.sh
cd ../../../..
```

## First Test

Run the example to verify everything works:

```bash
python example.py
```

This will:
- Download a test image
- Generate 3D geometry
- Apply texture
- Save to `example_output.glb`

## Your First Conversion

### From a Local Image:

```bash
python image_to_3d.py --input path/to/your/image.jpg --output mymodel.glb
```

### From a URL:

```bash
python image_to_3d.py --input https://example.com/image.jpg --output model.glb
```

### Quick Mode (No Texture):

```bash
python image_to_3d.py --input image.jpg --output model.glb --no-texture
```

### Text to 3D:

```bash
python image_to_3d.py --prompt "a red apple" --output apple.glb --no-texture
```

## Viewing Your Models

### Online (Easiest):

1. Go to https://gltf-viewer.donmccurdy.com/
2. Drag and drop your `.glb` file
3. View and rotate your 3D model!

### Desktop Software:

Download and install:
- **Blender** (Free): https://www.blender.org/
- **MeshLab** (Free): https://www.meshlab.net/

## Common Issues

### "ImportError: No module named hy3dgen"

Solution:
```bash
cd Hunyuan3D-2
pip install -e .
cd ..
```

### "CUDA out of memory"

Solutions:
- Use `--no-texture` flag
- Close other GPU applications
- Use a smaller input image

### Slow Performance

Solutions:
- Check GPU is available: `python -c "import torch; print(torch.cuda.is_available())"`
- Use `--no-texture` for faster generation
- Update GPU drivers

## Tips for Best Results

1. **Image Quality**: Use clear, well-lit images
2. **Background**: Simple or white backgrounds work best
3. **Subject**: Single objects work better than complex scenes
4. **Size**: 512x512 or 1024x1024 images are ideal

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Experiment with different images
- Try text-to-3D generation
- Import models into Unity, Unreal Engine, or Blender

## Getting Help

- Check the [README.md](README.md) troubleshooting section
- Visit the Hunyuan3D-2 model page: https://huggingface.co/tencent/Hunyuan3D-2
- Review example code in `example.py`

Happy 3D modeling!
