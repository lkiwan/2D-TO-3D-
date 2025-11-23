@echo off
REM Installation script for Hunyuan3D-2 Image to 3D Converter (Windows)

echo ========================================================================
echo Hunyuan3D-2 Image to 3D Converter - Installation Script (Windows)
echo ========================================================================
echo.

REM Check Python version
echo Checking Python version...
python --version
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo Python found!
echo.

REM Step 1: Install Python dependencies
echo ========================================================================
echo Step 1: Installing Python dependencies
echo ========================================================================
echo.

pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo Error: Failed to install Python dependencies
    pause
    exit /b 1
)

echo Python dependencies installed successfully!
echo.

REM Step 2: Clone Hunyuan3D-2
echo ========================================================================
echo Step 2: Cloning Hunyuan3D-2 repository
echo ========================================================================
echo.

if exist "Hunyuan3D-2" (
    echo Hunyuan3D-2 directory already exists. Skipping clone.
) else (
    git clone https://huggingface.co/tencent/Hunyuan3D-2

    if %errorlevel% neq 0 (
        echo Error: Failed to clone Hunyuan3D-2 repository
        echo Make sure Git is installed: https://git-scm.com/
        pause
        exit /b 1
    )

    echo Repository cloned successfully!
)

echo.

REM Step 3: Install Hunyuan3D-2
echo ========================================================================
echo Step 3: Installing Hunyuan3D-2 package
echo ========================================================================
echo.

cd Hunyuan3D-2
pip install -r requirements.txt
pip install -e .

if %errorlevel% neq 0 (
    echo Error: Failed to install Hunyuan3D-2
    cd ..
    pause
    exit /b 1
)

echo Hunyuan3D-2 installed successfully!
echo.

REM Step 4: Texture components (Windows note)
echo ========================================================================
echo Step 4: Texture Generation Components
echo ========================================================================
echo.
echo NOTE: Texture generation components require additional setup on Windows.
echo These components are optional - you can use geometry-only generation.
echo.
echo For texture support, you may need:
echo - Microsoft Visual C++ Build Tools
echo - CUDA Toolkit (if using GPU)
echo.
echo Skipping automatic installation of texture components.
echo See README.md for manual installation instructions if needed.
echo.

cd ..

echo.
echo ========================================================================
echo Installation Complete!
echo ========================================================================
echo.
echo Next steps:
echo 1. Test your installation:
echo    python example.py
echo.
echo 2. Convert your first image:
echo    python image_to_3d.py --input your_image.jpg --output model.glb
echo.
echo 3. Read the README.md for more usage examples
echo.
echo Happy 3D modeling!
echo ========================================================================
echo.
pause
