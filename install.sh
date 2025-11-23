#!/bin/bash

# Installation script for Hunyuan3D-2 Image to 3D Converter
# This script automates the installation process

echo "========================================================================"
echo "Hunyuan3D-2 Image to 3D Converter - Installation Script"
echo "========================================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Check if Python 3.8+
required_version="3.8"
if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo -e "${RED}Error: Python 3.8 or higher is required${NC}"
    exit 1
fi

echo -e "${GREEN}Python version OK${NC}"
echo ""

# Step 1: Install Python dependencies
echo "========================================================================"
echo "Step 1: Installing Python dependencies"
echo "========================================================================"
echo ""

pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Failed to install Python dependencies${NC}"
    exit 1
fi

echo -e "${GREEN}Python dependencies installed successfully${NC}"
echo ""

# Step 2: Clone Hunyuan3D-2
echo "========================================================================"
echo "Step 2: Cloning Hunyuan3D-2 repository"
echo "========================================================================"
echo ""

if [ -d "Hunyuan3D-2" ]; then
    echo -e "${YELLOW}Hunyuan3D-2 directory already exists. Skipping clone.${NC}"
else
    git clone https://huggingface.co/tencent/Hunyuan3D-2

    if [ $? -ne 0 ]; then
        echo -e "${RED}Error: Failed to clone Hunyuan3D-2 repository${NC}"
        exit 1
    fi

    echo -e "${GREEN}Repository cloned successfully${NC}"
fi

echo ""

# Step 3: Install Hunyuan3D-2
echo "========================================================================"
echo "Step 3: Installing Hunyuan3D-2 package"
echo "========================================================================"
echo ""

cd Hunyuan3D-2
pip install -r requirements.txt
pip install -e .

if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Failed to install Hunyuan3D-2${NC}"
    exit 1
fi

echo -e "${GREEN}Hunyuan3D-2 installed successfully${NC}"
echo ""

# Step 4: Install texture generation components (optional)
echo "========================================================================"
echo "Step 4: Installing texture generation components (optional)"
echo "========================================================================"
echo ""
echo "This step is optional but recommended for high-quality texture synthesis."
read -p "Do you want to install texture generation components? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Installing custom rasterizer..."
    cd hy3dgen/texgen/custom_rasterizer
    python3 setup.py install

    if [ $? -ne 0 ]; then
        echo -e "${YELLOW}Warning: Failed to install custom rasterizer${NC}"
        echo "You can still use geometry generation without texture"
    else
        echo -e "${GREEN}Custom rasterizer installed${NC}"
    fi

    echo ""
    echo "Installing differentiable renderer..."
    cd ../differentiable_renderer
    bash compile_mesh_painter.sh

    if [ $? -ne 0 ]; then
        echo -e "${YELLOW}Warning: Failed to install differentiable renderer${NC}"
        echo "You can still use geometry generation without texture"
    else
        echo -e "${GREEN}Differentiable renderer installed${NC}"
    fi

    cd ../../..
else
    echo "Skipping texture generation components"
    echo "You can install them later if needed"
fi

# Return to project directory
cd ..

echo ""
echo "========================================================================"
echo "Installation Complete!"
echo "========================================================================"
echo ""
echo "Next steps:"
echo "1. Test your installation:"
echo "   python example.py"
echo ""
echo "2. Convert your first image:"
echo "   python image_to_3d.py --input your_image.jpg --output model.glb"
echo ""
echo "3. Read the README.md for more usage examples"
echo ""
echo -e "${GREEN}Happy 3D modeling!${NC}"
echo "========================================================================"
