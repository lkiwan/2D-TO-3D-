"""
Example script to test the image to 3D conversion using Hunyuan3D-2.
This demonstrates both geometry generation and texture synthesis.
"""

import torch
import os


def run_example():
    """Run a simple example conversion."""
    print("=" * 70)
    print("Image to 3D Conversion - Hunyuan3D-2 Example")
    print("=" * 70)

    try:
        from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline
        from hy3dgen.texgen import Hunyuan3DPaintPipeline
    except ImportError:
        print("\nError: Hunyuan3D-2 library not installed!")
        print("\nPlease install it by running:")
        print("  1. git clone https://huggingface.co/tencent/Hunyuan3D-2")
        print("  2. cd Hunyuan3D-2")
        print("  3. pip install -r requirements.txt")
        print("\nFor texture generation, also run:")
        print("  4. cd hy3dgen/texgen/custom_rasterizer && python3 setup.py install")
        print("  5. cd hy3dgen/texgen/differentiable_renderer && bash compile_mesh_painter.sh")
        print("\nThen return to this directory and run the example again.")
        return

    # Check CUDA availability
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\nUsing device: {device}")

    if device == "cpu":
        print("\nWARNING: Running on CPU. This will be very slow!")
        print("For better performance, use a CUDA-capable GPU.\n")

    # Example image URL
    example_image = "https://huggingface.co/datasets/dylanebert/iso3d/resolve/main/jpg@512/a_cat_statue.jpg"

    print("\n" + "=" * 70)
    print("STAGE 1: Geometry Generation")
    print("=" * 70)

    # Load the shape generation pipeline
    print("\nLoading Hunyuan3D-DiT model...")
    print("(This may take a few minutes on first run)")

    shape_pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        'tencent/Hunyuan3D-2'
    )

    print("Model loaded successfully!")

    # Generate 3D geometry
    print(f"\nGenerating 3D geometry from image...")
    print(f"Image: {example_image}")

    mesh = shape_pipeline(image=example_image)[0]

    print("Geometry generation complete!")

    print("\n" + "=" * 70)
    print("STAGE 2: Texture Synthesis")
    print("=" * 70)

    # Load the texture generation pipeline
    print("\nLoading Hunyuan3D-Paint model...")

    texture_pipeline = Hunyuan3DPaintPipeline.from_pretrained(
        'tencent/Hunyuan3D-2'
    )

    print("Model loaded successfully!")

    # Generate texture
    print("\nSynthesizing high-resolution texture...")
    print("(This may take several minutes)")

    mesh = texture_pipeline(mesh, image=example_image)

    print("Texture generation complete!")

    # Save the result
    output_path = "example_output.glb"

    print("\n" + "=" * 70)
    print("Saving Result")
    print("=" * 70)
    print(f"\nSaving 3D model to: {output_path}")

    mesh.export(output_path, file_type='glb')

    print("\n" + "=" * 70)
    print("SUCCESS!")
    print("=" * 70)
    print(f"\n3D model saved to: {output_path}")
    print("\nYou can view this file using:")
    print("  - Blender: https://www.blender.org/")
    print("  - Online GLB viewers: https://gltf-viewer.donmccurdy.com/")
    print("  - Unity, Unreal Engine, or other 3D software")
    print("\n" + "=" * 70)


def run_simple_example():
    """Run a simpler example with just geometry (no texture)."""
    print("=" * 70)
    print("Simple Example - Geometry Only (Faster)")
    print("=" * 70)

    try:
        from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline
    except ImportError:
        print("\nError: Hunyuan3D-2 library not installed!")
        print("See installation instructions above.")
        return

    # Check CUDA availability
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\nUsing device: {device}")

    # Load the shape generation pipeline
    print("\nLoading Hunyuan3D-DiT model...")

    shape_pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        'tencent/Hunyuan3D-2'
    )

    print("Model loaded!")

    # Example: Text to 3D
    prompt = "a wooden chair"
    print(f"\nGenerating 3D model from text: '{prompt}'")

    mesh = shape_pipeline(prompt=prompt)[0]

    # Save
    output_path = "simple_example.glb"
    mesh.export(output_path, file_type='glb')

    print(f"\nSuccess! Saved to: {output_path}")


if __name__ == "__main__":
    import sys

    print("\nHunyuan3D-2 Examples")
    print("\nChoose an example to run:")
    print("  1. Full example (image to 3D with texture)")
    print("  2. Simple example (text to 3D, geometry only)")

    if len(sys.argv) > 1:
        choice = sys.argv[1]
    else:
        choice = input("\nEnter choice (1 or 2, default=1): ").strip() or "1"

    try:
        if choice == "2":
            run_simple_example()
        else:
            run_example()
    except Exception as e:
        print(f"\nError: {str(e)}")
        print("\nPlease ensure:")
        print("1. All dependencies are installed")
        print("2. You have a stable internet connection")
        print("3. You have enough disk space for the models")
        raise
