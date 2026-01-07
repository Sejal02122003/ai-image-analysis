import os
import base64
from dotenv import load_dotenv
from groq import Groq

import utils.transport
import utils.session
# Load API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def encode_image(image_path):
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    with open(image_path, "rb") as image:
        return base64.b64encode(image.read()).decode("utf-8")


image_path = "images/image 2.jpg"

image_base64 = encode_image(image_path)

response = client.chat.completions.create(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe what you see in this image."},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_base64}"
                    }
                }
            ]
        }
    ],
    temperature=0.3
)

print("\n✅ AI RESPONSE:\n")
print(response.choices[0].message.content)
