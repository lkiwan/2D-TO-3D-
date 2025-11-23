import torch
import requests
import argparse
import os
import time
from io import BytesIO
from PIL import Image
from datetime import timedelta


def load_image(image_source):
    """
    Load an image from a URL or local file path.

    Args:
        image_source: URL or file path to the image

    Returns:
        PIL Image object
    """
    if image_source.startswith(('http://', 'https://')):
        print(f"Downloading image from URL: {image_source}")
        response = requests.get(image_source)
        response.raise_for_status()
        return Image.open(BytesIO(response.content))
    else:
        print(f"Loading image from file: {image_source}")
        if not os.path.exists(image_source):
            raise FileNotFoundError(f"Image file not found: {image_source}")
        return Image.open(image_source)


def convert_image_to_3d(image_source, output_path="output.glb", with_texture=True, prompt=None):
    """
    Convert an image to a 3D model using the Hunyuan3D-2 model.

    Args:
        image_source: URL or file path to the input image
        output_path: Path where the output file will be saved (supports .glb, .obj)
        with_texture: Whether to generate texture (True) or just geometry (False)
        prompt: Optional text prompt for text-to-3D generation
    """
    try:
        from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline
        if with_texture:
            from hy3dgen.texgen import Hunyuan3DPaintPipeline
    except ImportError:
        print("\nError: Hunyuan3D-2 library not installed!")
        print("\nPlease install it by running:")
        print("  git clone https://huggingface.co/tencent/Hunyuan3D-2")
        print("  cd Hunyuan3D-2")
        print("  pip install -r requirements.txt")
        print("\nFor texture generation, also run:")
        print("  cd hy3dgen/texgen/custom_rasterizer && python3 setup.py install")
        print("  cd hy3dgen/texgen/differentiable_renderer && bash compile_mesh_painter.sh")
        raise

    # Start total timer
    total_start_time = time.time()

    # Check for CUDA availability
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        print("\n" + "!" * 60)
        print("WARNING: CUDA not available. Running on CPU will be VERY SLOW.")
        print("Expected time: 15-30 minutes (vs 2-5 minutes on GPU)")
        print("Consider using a GPU for better performance.")
        print("!" * 60)

    print(f"\nUsing device: {device}")
    print("=" * 60)

    # Stage 1: Shape Generation
    print("\n[Stage 1/2] Generating 3D Geometry")
    print("-" * 60)

    stage1_start = time.time()
    print("Loading Hunyuan3D-DiT model...")
    print("(First run will download ~2GB model - this may take several minutes)")

    model_load_start = time.time()
    shape_pipeline = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained(
        'tencent/Hunyuan3D-2'
    )
    model_load_time = time.time() - model_load_start

    print(f"✓ Model loaded in {timedelta(seconds=int(model_load_time))}")

    # Load the input image
    if image_source:
        input_image = load_image(image_source)
        print(f"✓ Image loaded: {input_image.size}")

        print("\nGenerating 3D geometry...")
        if device == "cpu":
            print("⏱ Estimated time: 10-20 minutes on CPU (please be patient)")
            print("💡 Tip: You can monitor CPU usage in Task Manager")
        else:
            print("⏱ Estimated time: 1-3 minutes on GPU")

        gen_start = time.time()
        mesh = shape_pipeline(image=image_source)[0]
        gen_time = time.time() - gen_start

        print(f"✓ Geometry generated in {timedelta(seconds=int(gen_time))}")

    elif prompt:
        print(f"Generating from text prompt: '{prompt}'")
        if device == "cpu":
            print("⏱ Estimated time: 10-20 minutes on CPU (please be patient)")
        else:
            print("⏱ Estimated time: 1-3 minutes on GPU")

        gen_start = time.time()
        mesh = shape_pipeline(prompt=prompt)[0]
        gen_time = time.time() - gen_start

        print(f"✓ Geometry generated in {timedelta(seconds=int(gen_time))}")
    else:
        raise ValueError("Either image_source or prompt must be provided")

    stage1_time = time.time() - stage1_start
    print(f"\n✓ Stage 1 completed in {timedelta(seconds=int(stage1_time))}")

    # Stage 2: Texture Generation (optional)
    if with_texture and image_source:
        print("\n[Stage 2/2] Generating High-Resolution Texture")
        print("-" * 60)

        stage2_start = time.time()
        print("Loading Hunyuan3D-Paint model...")

        model_load_start = time.time()
        texture_pipeline = Hunyuan3DPaintPipeline.from_pretrained(
            'tencent/Hunyuan3D-2'
        )
        model_load_time = time.time() - model_load_start

        print(f"✓ Model loaded in {timedelta(seconds=int(model_load_time))}")

        print("\nSynthesizing texture...")
        if device == "cpu":
            print("⏱ Estimated time: 5-10 minutes on CPU")
        else:
            print("⏱ Estimated time: 1-2 minutes on GPU")

        tex_start = time.time()
        mesh = texture_pipeline(mesh, image=image_source)
        tex_time = time.time() - tex_start

        print(f"✓ Texture generated in {timedelta(seconds=int(tex_time))}")

        stage2_time = time.time() - stage2_start
        print(f"\n✓ Stage 2 completed in {timedelta(seconds=int(stage2_time))}")

    elif with_texture:
        print("\n[Stage 2/2] Skipped (no reference image for texture)")

    # Save the result
    print("\n" + "=" * 60)
    print("SAVING MODEL")
    print("=" * 60)
    print(f"Saving 3D model to: {output_path}")

    # Determine file format from extension
    file_ext = os.path.splitext(output_path)[1].lower()

    save_start = time.time()
    if file_ext == '.glb':
        mesh.export(output_path, file_type='glb')
    elif file_ext == '.obj':
        mesh.export(output_path, file_type='obj')
    elif file_ext == '.ply':
        mesh.export(output_path, file_type='ply')
    else:
        # Default to GLB if no recognized extension
        if not file_ext:
            output_path += '.glb'
        mesh.export(output_path, file_type='glb')

    save_time = time.time() - save_start
    total_time = time.time() - total_start_time

    print(f"✓ Saved in {timedelta(seconds=int(save_time))}")

    print("\n" + "=" * 60)
    print("✓ GENERATION COMPLETE!")
    print("=" * 60)
    print(f"Output file: {output_path}")
    print(f"Total time: {timedelta(seconds=int(total_time))}")
    print("\nView your 3D model online:")
    print("  → https://gltf-viewer.donmccurdy.com/")
    print("\nOr use desktop software:")
    print("  → Blender (https://www.blender.org/)")
    print("  → MeshLab, Unity, Unreal Engine")
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Convert 2D images to 3D models using Hunyuan3D-2",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Image to 3D with texture (full quality)
  python image_to_3d.py --input image.jpg --output model.glb

  # Image to 3D (geometry only, faster)
  python image_to_3d.py --input image.jpg --output model.glb --no-texture

  # Text to 3D
  python image_to_3d.py --prompt "a wooden chair" --output chair.glb --no-texture

  # Convert from URL
  python image_to_3d.py --input https://example.com/image.jpg --output model.obj

Supported output formats: .glb, .obj, .ply
        """
    )

    parser.add_argument(
        "--input",
        "-i",
        help="Input image path (local file or URL)"
    )

    parser.add_argument(
        "--output",
        "-o",
        default="output.glb",
        help="Output file path (default: output.glb). Supports .glb, .obj, .ply"
    )

    parser.add_argument(
        "--prompt",
        "-p",
        help="Text prompt for text-to-3D generation (alternative to --input)"
    )

    parser.add_argument(
        "--no-texture",
        action="store_true",
        help="Skip texture generation (faster, geometry only)"
    )

    args = parser.parse_args()

    # Validate input
    if not args.input and not args.prompt:
        parser.error("Either --input or --prompt must be provided")

    if args.input and args.prompt:
        print("Warning: Both --input and --prompt provided. Using --input (image)")
        args.prompt = None

    try:
        convert_image_to_3d(
            image_source=args.input,
            output_path=args.output,
            with_texture=not args.no_texture,
            prompt=args.prompt
        )
        print("\nConversion completed successfully!")
    except Exception as e:
        print(f"\nError during conversion: {str(e)}")
        raise


if __name__ == "__main__":
    main()
