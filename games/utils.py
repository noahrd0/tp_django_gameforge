"""
Utility functions for using local Hugging Face models with transformers
"""
import io
from PIL import Image
from django.conf import settings
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch

# Cache models in memory
_text_pipeline = None
_image_pipeline = None


def get_text_pipeline():
    """Get or create text generation pipeline"""
    global _text_pipeline
    if _text_pipeline is None:
        print("Loading text generation model (first time only)...")
        # Use Flan-T5 - much better at following instructions!
        _text_pipeline = pipeline(
            "text2text-generation",
            model="google/flan-t5-base",  # Better at structured tasks
            device="cpu"  # Use CPU (change to "cuda" if you have GPU)
        )
    return _text_pipeline


def query_text_generation(prompt, max_tokens=1000):
    """
    Generate text using Flan-T5 (text2text model)
    """
    pipe = get_text_pipeline()
    
    # Flan-T5 works with direct instructions
    # Add repetition penalty to avoid loops
    result = pipe(
        prompt,
        max_new_tokens=min(max_tokens, 100),  # Shorter to avoid repetition
        do_sample=True,
        temperature=0.9,
        top_p=0.95,
        repetition_penalty=2.0,  # Penalize repetitions heavily
        no_repeat_ngram_size=3   # Don't repeat 3-word sequences
    )
    
    # Extract generated text
    generated = result[0]['generated_text'].strip()
    
    # Additional cleanup: remove obvious repetitions
    sentences = generated.split('. ')
    unique_sentences = []
    seen = set()
    for sentence in sentences:
        # Keep only unique sentences
        if sentence.lower() not in seen and len(sentence) > 10:
            unique_sentences.append(sentence)
            seen.add(sentence.lower())
    
    generated = '. '.join(unique_sentences[:3])  # Max 3 sentences
    if generated and not generated.endswith('.'):
        generated += '.'
    
    return generated


def get_image_pipeline():
    """Get or create image generation pipeline"""
    global _image_pipeline
    if _image_pipeline is None:
        print("Loading image generation model (this will take a while first time)...")
        from diffusers import StableDiffusionPipeline
        
        # Use Stable Diffusion 1.5 (smaller and faster)
        _image_pipeline = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float32,  # Use float32 for CPU
            safety_checker=None  # Disable safety checker for speed
        )
        _image_pipeline.to("cpu")
    return _image_pipeline


def query_image_generation(prompt):
    """
    Generate image using Pollinations.ai (free API)
    """
    import requests
    from io import BytesIO
    
    # Use Pollinations.ai - free and fast!
    url = f"https://image.pollinations.ai/prompt/{prompt.replace(' ', '%20')}"
    
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        # Convert to PIL Image
        image = Image.open(BytesIO(response.content))
        return image
    except Exception as e:
        print(f"Error generating image: {e}")
        # Return None to skip image if it fails
        return None


def generate_with_retry(query_func, *args, max_retries=3, **kwargs):
    """
    Retry a query function multiple times in case of failure
    """
    for attempt in range(max_retries):
        try:
            result = query_func(*args, **kwargs)
            if result:
                return result
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            continue
    return None

