"""
Quick test script to generate a simple 3D model from text.
This is the fastest way to test if everything is working.
"""

import torch
import time
from datetime import timedelta
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


def quick_test():
    """Run a quick test generation."""
    print("=" * 70)
    print("QUICK TEST - Text to 3D Generation")
    print("=" * 70)

    # Start timer
    start_time = time.time()

    # Check setup
    try:
        from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline
    except ImportError:
        print("\n[ERROR] Hunyuan3D-2 library not installed!")
        print("\nPlease run the installation first:")
        print("  cd Hunyuan3D-2")
        print("  pip install -e .")
        return

    # Check CUDA
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\n[OK] Device: {device}")

    if device == "cpu":
        print("\n" + "!" * 70)
        print("[WARNING] Running on CPU - This will take 10-20 minutes!")
        print("!" * 70)
        print("\n[TIP] Tips while waiting:")
        print("  - Open Task Manager to monitor CPU usage (should be ~100%)")
        print("  - You can minimize this window but don't close it")
        print("  - Get a coffee!")
        print()
    else:
        print("\n[OK] GPU detected - This should take 1-3 minutes")

    # Load model
    print("\n[1/3] Loading Model")
    print("-" * 70)
    print("Downloading model on first run (~2GB)...")

    model_start = time.time()
    pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        'tencent/Hunyuan3D-2'
    )
    model_time = time.time() - model_start

    print(f"[OK] Model loaded in {timedelta(seconds=int(model_time))}")

    # Generate 3D
    print("\n[2/3] Generating 3D Model")
    print("-" * 70)

    prompt = "a small red cube"
    print(f"Prompt: '{prompt}'")

    if device == "cpu":
        print("\n[TIME] Estimated time: 10-20 minutes")
        print("[WORKING] Starting generation... (patience is a virtue!)")
    else:
        print("\n[TIME] Estimated time: 1-3 minutes")
        print("[WORKING] Starting generation...")

    gen_start = time.time()
    mesh = pipeline(prompt=prompt)[0]
    gen_time = time.time() - gen_start

    print(f"[OK] Generated in {timedelta(seconds=int(gen_time))}")

    # Save
    print("\n[3/3] Saving Model")
    print("-" * 70)

    output_path = "test_cube.glb"
    mesh.export(output_path, file_type='glb')

    total_time = time.time() - start_time

    print(f"[OK] Saved to: {output_path}")

    # Summary
    print("\n" + "=" * 70)
    print("[SUCCESS] TEST COMPLETE!")
    print("=" * 70)
    print(f"\nTotal time: {timedelta(seconds=int(total_time))}")
    print(f"Output: {output_path}")
    print("\nView your 3D cube online:")
    print("  1. Go to: https://gltf-viewer.donmccurdy.com/")
    print("  2. Drag and drop 'test_cube.glb'")
    print("  3. Rotate and zoom with your mouse!")
    print("\n" + "=" * 70)

    if device == "cpu":
        print("\n[TIP] For faster generation (2-5 min instead of 15-20 min):")
        print("   -> Use a computer with NVIDIA GPU")
        print("   -> Or use Google Colab (free GPU)")
    print()


if __name__ == "__main__":
    try:
        quick_test()
    except KeyboardInterrupt:
        print("\n\n[CANCELLED] Generation cancelled by user")
    except Exception as e:
        print(f"\n\n[ERROR] Error: {str(e)}")
        print("\nPlease check:")
        print("1. All dependencies are installed")
        print("2. You have internet connection (for model download)")
        print("3. You have ~10GB free disk space")
        raise
