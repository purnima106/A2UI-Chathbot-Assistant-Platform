### Purpose
#Talk to OpenAI securely and as JSON-only A2UI.

### Code to put INSIDE this file

import os
import json
from openai import OpenAI

class LLMClient:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    async def generate(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": """
You are an enterprise A2UI assistant.
Respond ONLY with valid JSON that matches the allowed A2UI schema:
{
  "version": "1.0",
  "components": []
}
Allowed types: summary, calendar, task_list, text
No extra keys, no markdown, no explanation.
                """},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )
        return response.choices[0].message.content
