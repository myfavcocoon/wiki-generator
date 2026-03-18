from openai import OpenAI
from config import XAI_API_KEY, XAI_BASE_URL, DEFAULT_TEMPERATURE

client = OpenAI(
    api_key=XAI_API_KEY,
    base_url=XAI_BASE_URL
)


def generate(model, prompt):

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=DEFAULT_TEMPERATURE
    )

    return response.choices[0].message.content