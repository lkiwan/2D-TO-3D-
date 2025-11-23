# 🤖 AI-Powered Image to 3D Model Generator

> Convert 2D images into high-quality 3D models using deep learning and diffusion transformers

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Hugging Face](https://img.shields.io/badge/🤗-Hugging%20Face-yellow.svg)](https://huggingface.co/tencent/Hunyuan3D-2)

A deep learning project that leverages Tencent's **Hunyuan3D-2** diffusion transformer model to convert 2D images into production-ready 3D models. Built with PyTorch and optimized for GPU acceleration.

---

## ✨ Features

- 🎨 **AI-Powered Generation**: Uses state-of-the-art diffusion transformers (similar to DALL-E/Stable Diffusion)
- 🚀 **Two-Stage Pipeline**: Geometry generation + high-resolution texture synthesis
- 📦 **Multiple Export Formats**: GLB, OBJ, PLY
- ⚡ **GPU Accelerated**: Optimized for CUDA-capable GPUs (2-5 min generation)
- ☁️ **Cloud Ready**: Includes Google Colab notebook for free GPU access
- 🎯 **Easy to Use**: Simple Python API and command-line interface

---

## 🎓 Technical Overview

This project implements a **generative AI pipeline** using:

- **Neural Networks**: Diffusion Transformers with ~1B parameters
- **Deep Learning Framework**: PyTorch + Hugging Face
- **Computer Vision**: Image encoding and 3D reconstruction
- **Neural Rendering**: Texture synthesis and UV mapping
- **GPU Computing**: CUDA-accelerated inference

### Architecture

```
Input Image → Image Encoder → Diffusion Model (50-100 steps) → 3D Decoder → Mesh
                                      ↓
                            Texture Pipeline (Optional)
                                      ↓
                          High-Resolution Textured 3D Model
```

---

## 🚀 Quick Start

### Option 1: Google Colab (Recommended - FREE GPU!)

Perfect if you don't have a GPU. Get started in 5 minutes:

1. Open the notebook: **[Hunyuan3D_Colab.ipynb](Hunyuan3D_Colab.ipynb)**
2. Upload to [Google Colab](https://colab.research.google.com/)
3. Enable GPU: `Runtime → Change runtime type → T4 GPU`
4. Run all cells

See **[GOOGLE_COLAB_GUIDE.md](GOOGLE_COLAB_GUIDE.md)** for detailed instructions.

### Option 2: Local Installation (Requires NVIDIA GPU)

```bash
# Clone this repository
git clone https://github.com/YOUR_USERNAME/image-to-3d-ai.git
cd image-to-3d-ai

# Install dependencies
pip install -r requirements.txt

# Install Hunyuan3D-2
git clone https://github.com/Tencent/Hunyuan3D-2.git
cd Hunyuan3D-2
pip install -r requirements.txt
pip install -e .
cd ..

# Convert your first image!
python image_to_3d.py --input your_image.jpg --output model.glb
```

---

## 💻 Usage

### Command Line Interface

```bash
# Basic usage - Image to 3D with texture
python image_to_3d.py --input image.jpg --output model.glb

# Faster - Geometry only (no texture)
python image_to_3d.py --input image.jpg --output model.glb --no-texture

# From URL
python image_to_3d.py --input https://example.com/image.jpg --output model.glb
```

### Python API

```python
from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline
from hy3dgen.texgen import Hunyuan3DPaintPipeline

# Stage 1: Generate geometry
shape_pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained('tencent/Hunyuan3D-2')
mesh = shape_pipeline(image='your_image.jpg')[0]

# Stage 2: Add texture (optional)
texture_pipeline = Hunyuan3DPaintPipeline.from_pretrained('tencent/Hunyuan3D-2')
mesh = texture_pipeline(mesh, image='your_image.jpg')

# Export
mesh.export('output.glb', file_type='glb')
```

---

## 📊 Performance

| Hardware | Geometry Only | With Texture | Total |
|----------|---------------|--------------|-------|
| **GPU (T4)** | 1-3 min | 2-4 min | 3-5 min |
| **GPU (RTX 3080)** | 30-60 sec | 1-2 min | 2-3 min |
| **CPU** | ❌ Not supported | ❌ Not supported | - |

**Note**: Requires CUDA-capable GPU with 8GB+ VRAM

---

## 🎯 Use Cases

- 🎮 **Game Development**: Create 3D assets from concept art
- 🏗️ **Architecture**: Convert 2D designs to 3D models
- 🛍️ **E-Commerce**: Product visualization
- 🎨 **Digital Art**: Transform drawings into 3D sculptures
- 📱 **AR/VR**: Generate 3D content for immersive experiences

---

## 🖼️ Examples

### Input → Output

| Input Image | 3D Model (GLB) |
|-------------|----------------|
| 2D Character Art | Rotatable 3D Character |
| Product Photo | 3D Product Model |
| Statue Image | 3D Mesh with Texture |

*Examples coming soon - add your own results!*

---

## 🛠️ Technologies Used

- **PyTorch** - Deep learning framework
- **Hugging Face** - Model repository and transformers
- **Trimesh** - 3D mesh processing
- **NumPy** - Numerical computing
- **OpenCV** - Image processing
- **Google Colab** - Cloud GPU platform

---

## 📁 Project Structure

```
image-to-3d-ai/
├── image_to_3d.py          # Main CLI script
├── example.py              # Example usage
├── quick_test.py           # Quick testing script
├── requirements.txt        # Python dependencies
├── Hunyuan3D_Colab.ipynb  # Google Colab notebook
├── GOOGLE_COLAB_GUIDE.md  # Complete Colab guide
├── QUICKSTART.md          # Quick start guide
└── README.md              # This file
```

---

## 🎓 Learning Resources

This project demonstrates:

- ✅ **Machine Learning**: Diffusion models, neural networks
- ✅ **Deep Learning**: PyTorch, model inference
- ✅ **Computer Vision**: Image processing, 3D reconstruction
- ✅ **Cloud Computing**: GPU utilization, Colab integration
- ✅ **Python**: Advanced libraries, API design

Great for:
- Data Science students
- ML/AI portfolio projects
- Computer Vision learning
- 3D graphics exploration

---

## 🔧 Requirements

- Python 3.8+
- CUDA-capable GPU (8GB+ VRAM) OR Google Colab
- ~10GB disk space
- Internet connection (for model download)

---

## 📖 Documentation

- **[GOOGLE_COLAB_GUIDE.md](GOOGLE_COLAB_GUIDE.md)** - Complete guide for Google Colab
- **[QUICKSTART.md](QUICKSTART.md)** - Quick start guide
- **[Hunyuan3D-2 Model Card](https://huggingface.co/tencent/Hunyuan3D-2)** - Official model documentation

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- 🐛 Report bugs
- 💡 Suggest features
- 📖 Improve documentation
- 🎨 Share your results

---

## 📝 License

This project is open source. The Hunyuan3D-2 model is provided by Tencent under their license.

See the [Hunyuan3D-2 License](https://huggingface.co/tencent/Hunyuan3D-2) for model terms.

---

## 🙏 Acknowledgments

- **Tencent** - For the Hunyuan3D-2 model
- **Hugging Face** - For model hosting and transformers library
- **PyTorch** - For the deep learning framework

---

## 📧 Contact

Created as part of Master's studies in Finance and Data Science.

Feel free to reach out for collaboration or questions!

---

## 🌟 Show Your Support

If this project helped you, please give it a ⭐ on GitHub!

---

**Built with ❤️ using AI and Deep Learning**
