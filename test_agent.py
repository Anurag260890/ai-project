from openai import OpenAI
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Send request
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Say hello like a friendly AI assistant"}
    ]
)

# Print output
print(response.choices[0].message.content)