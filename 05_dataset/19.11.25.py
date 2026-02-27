# Generating Artistic Images with Dreamlike Diffusion
from diffusers import StableDiffusionPipeline, DiffusionPipeline
import torch
import matplotlib.pyplot as plt

artistic_model = 'dreamlike-art/dreamlike-diffusion-1.0'
pipe = StableDiffusionPipeline.from_pretrained(artistic_model, torch_dtype=torch.float16, use_safetensors=True).to('cuda')

prompts = {
    'Dreamlike Landscape':
    'dreamlikeart, ethereal fantasy landscape with floating islands, glowing waterfalls, bioluminescent plants, dramatic clouds, soft cinematic lighting, hyper-detailed, ultrarealistic, vibrant colors, mystical atmosphere, concept-art style, 8k',
    'Floating Crystal City': 'dreamlikeart, a futuristic sky city built from floating crystals and gold bridges, neon accents, clouds swirling below, ultra sharp details, vibrant cyber-fantasy aesthetic, wide angle, concept art, 8k'
}

for name, prompt in prompts.items():
  print(f'Generating image - {name}')
  image = pipe(prompt).images[0]

  plt.figure(figsize=(6, 6))
  plt.imshow(image)
  plt.axis('off')
  plt.title(name)
  plt.show()

print(50*'=')
  

# Text-to-Speech Synthesis
from transformers import pipeline
from IPython.display import Audio

prompt = 'Matplotlib is a comprehensive library for creating static, animated, and interactive visualizations in Python.'
pipe = pipeline('text-to-speech', model='facebook/mms-tts-eng', device='cuda')
output = pipe(prompt)

Audio(output['audio'], rate=output['sampling_rate'])
