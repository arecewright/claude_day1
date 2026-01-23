#!/usr/bin/env python3
"""
Nano Banana / Gemini Image Generator
A reusable script for generating images using Google's Gemini API.
Works with Python 3.7+ using standard library + requests.

Supports both:
- Gemini 2.0 Flash (free tier, default)
- Imagen 4 (requires billing)
"""

import os
import sys
import json
import base64
import argparse
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("Installing requests...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests", "-q"])
    import requests

# Default API key (can be overridden via environment variable)
DEFAULT_API_KEY = "AIzaSyAgBqab7GpC3_uTss6rtoLxQFZJ53oO79M"

# API endpoints
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
IMAGEN_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:predict"

# Available models
MODELS = {
    # Free tier models (Gemini with image generation)
    "flash": "gemini-2.0-flash-exp-image-generation",  # 2.0 image gen
    "flash25": "gemini-2.5-flash-image",               # 2.5 image gen
    "nano-banana": "gemini-3-pro-image-preview",       # 3.0 pro (preview)
    # Paid tier models (Imagen - requires billing)
    "imagen4": "imagen-4.0-generate-001",
    "imagen4-ultra": "imagen-4.0-ultra-generate-001",
    "imagen4-fast": "imagen-4.0-fast-generate-001",
}

# Available aspect ratios
ASPECT_RATIOS = ["1:1", "16:9", "9:16", "4:3", "3:4"]

# Available resolutions
RESOLUTIONS = ["1K", "2K"]


def is_imagen_model(model_name: str) -> bool:
    """Check if the model is an Imagen model."""
    return "imagen" in model_name.lower()


def generate_with_gemini(
    prompt: str,
    model_name: str,
    aspect_ratio: str,
    api_key: str,
) -> bytes:
    """Generate image using Gemini 2.0 Flash."""
    url = GEMINI_API_URL.format(model=model_name)

    headers = {"Content-Type": "application/json"}

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": f"Generate an image: {prompt}"}
                ]
            }
        ],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
        }
    }

    response = requests.post(
        f"{url}?key={api_key}",
        headers=headers,
        json=payload,
        timeout=180
    )

    if response.status_code != 200:
        try:
            error_data = response.json()
            error_msg = error_data.get("error", {}).get("message", response.text)
        except:
            error_msg = response.text
        raise RuntimeError(f"API error ({response.status_code}): {error_msg}")

    result = response.json()
    candidates = result.get("candidates", [])

    if not candidates:
        raise RuntimeError("No response generated.")

    for candidate in candidates:
        content = candidate.get("content", {})
        parts = content.get("parts", [])

        for part in parts:
            if "inlineData" in part:
                image_b64 = part["inlineData"]["data"]
                return base64.b64decode(image_b64)

    raise RuntimeError("No image in response. Model may have responded with text only.")


def generate_with_imagen(
    prompt: str,
    model_name: str,
    aspect_ratio: str,
    resolution: str,
    num_images: int,
    api_key: str,
) -> list:
    """Generate images using Imagen (requires billing)."""
    url = IMAGEN_API_URL.format(model=model_name)

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    parameters = {
        "sampleCount": min(num_images, 4),
        "aspectRatio": aspect_ratio,
    }

    if "imagen-4" in model_name:
        parameters["imageSize"] = resolution

    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": parameters,
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=180
    )

    if response.status_code != 200:
        try:
            error_data = response.json()
            error_msg = error_data.get("error", {}).get("message", response.text)
        except:
            error_msg = response.text
        raise RuntimeError(f"API error ({response.status_code}): {error_msg}")

    result = response.json()
    predictions = result.get("predictions", [])

    if not predictions:
        raise RuntimeError("No images generated.")

    images = []
    for prediction in predictions:
        image_b64 = prediction.get("bytesBase64Encoded")
        if image_b64:
            images.append(base64.b64decode(image_b64))

    return images


def generate_image(
    prompt: str,
    model: str = "flash",
    aspect_ratio: str = "1:1",
    resolution: str = "1K",
    num_images: int = 1,
    output_dir: str = "generated_images",
    filename: str = None,
    api_key: str = None,
) -> list:
    """
    Generate image(s) from a text prompt.

    Args:
        prompt: Text description of the image to generate
        model: Model to use ('flash' for free, 'imagen4' etc. for paid)
        aspect_ratio: Aspect ratio (1:1, 16:9, 9:16, 4:3, 3:4)
        resolution: Output resolution - 1K or 2K (Imagen only)
        num_images: Number of images (1-4, Imagen only)
        output_dir: Directory to save generated images
        filename: Custom filename prefix
        api_key: Gemini API key

    Returns:
        List of paths to saved image files
    """
    key = api_key or os.environ.get("GEMINI_API_KEY") or DEFAULT_API_KEY
    model_name = MODELS.get(model, MODELS["flash"])

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"image_{timestamp}"

    print(f"Generating with {model_name}...")
    print(f"Prompt: {prompt[:100]}{'...' if len(prompt) > 100 else ''}")

    if is_imagen_model(model_name):
        # Imagen models (paid)
        print(f"Settings: {aspect_ratio}, {resolution}, {num_images} image(s)")
        images = generate_with_imagen(
            prompt, model_name, aspect_ratio, resolution, num_images, key
        )
    else:
        # Gemini models (free)
        print(f"Settings: {aspect_ratio}")
        image_bytes = generate_with_gemini(prompt, model_name, aspect_ratio, key)
        images = [image_bytes]

    saved_files = []
    for i, image_bytes in enumerate(images):
        if len(images) > 1:
            filepath = output_path / f"{filename}_{i+1}.png"
        else:
            filepath = output_path / f"{filename}.png"

        with open(filepath, "wb") as f:
            f.write(image_bytes)

        saved_files.append(str(filepath))
        print(f"Saved: {filepath}")

    return saved_files


def interactive_mode(api_key: str = None):
    """Run the generator in interactive mode."""
    print("\n=== Nano Banana Image Generator ===")
    print("Models: flash (free), imagen4/imagen4-fast/imagen4-ultra (paid)")
    print("Type 'quit' to exit\n")

    while True:
        try:
            prompt = input("\nPrompt: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if prompt.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not prompt:
            continue

        print("\nSettings (Enter for defaults):")

        try:
            model_input = input("Model [flash]: ").strip().lower()
            ratio_input = input(f"Aspect ratio {ASPECT_RATIOS} [1:1]: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        model = model_input if model_input in MODELS else "flash"
        aspect_ratio = ratio_input if ratio_input in ASPECT_RATIOS else "1:1"

        try:
            filepaths = generate_image(
                prompt=prompt,
                model=model,
                aspect_ratio=aspect_ratio,
                api_key=api_key,
            )
            print(f"\nSuccess! Generated {len(filepaths)} image(s)")
        except Exception as e:
            print(f"\nError: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Gemini/Imagen",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Models:
  flash          Gemini 2.0 Flash (FREE, default)
  imagen4        Imagen 4 (requires billing)
  imagen4-fast   Imagen 4 Fast (requires billing)
  imagen4-ultra  Imagen 4 Ultra (requires billing)
  imagen3        Imagen 3 (requires billing)

Examples:
  python image_generator.py "A sunset over mountains"
  python image_generator.py "A cat in space" --ratio 16:9
  python image_generator.py "Art" --model imagen4 --num 4
  python image_generator.py --interactive
        """,
    )

    parser.add_argument("prompt", nargs="?", help="Image prompt")
    parser.add_argument("-i", "--interactive", action="store_true", help="Interactive mode")
    parser.add_argument("-m", "--model", choices=list(MODELS.keys()), default="flash")
    parser.add_argument("-r", "--ratio", choices=ASPECT_RATIOS, default="1:1")
    parser.add_argument("--resolution", choices=RESOLUTIONS, default="1K", help="Imagen only")
    parser.add_argument("-n", "--num", type=int, choices=[1,2,3,4], default=1, help="Imagen only")
    parser.add_argument("-o", "--output", default="generated_images")
    parser.add_argument("-f", "--filename", help="Output filename prefix")
    parser.add_argument("--api-key", help="Gemini API key")

    args = parser.parse_args()

    if args.interactive:
        interactive_mode(api_key=args.api_key)
    elif args.prompt:
        try:
            filepaths = generate_image(
                prompt=args.prompt,
                model=args.model,
                aspect_ratio=args.ratio,
                resolution=args.resolution,
                num_images=args.num,
                output_dir=args.output,
                filename=args.filename,
                api_key=args.api_key,
            )
            print(f"\nDone! Generated {len(filepaths)} image(s)")
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
