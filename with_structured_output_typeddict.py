from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import json
from typing import Annotated

from pydantic import BaseModel

load_dotenv()

model=ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview"
)

#schema
prompt = """
Return ONLY valid JSON. No explanation, no markdown.

Schema(ANNOTED):
{   "key_themes": ["string – all key themes discussed in the review"],
  "summary": "string – a brief summary of the review",
  "sentiment": "string – one of [positive, negative, neutral]",
  "pros": ["string – list all pros mentioned"],
  "cons": ["string – list all cons mentioned"],
  "name":["str:write the name of reviewwr"]
}

text:
 I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

Pros:
Insanely powerful processor (great for gaming and productivity)
Stunning 200MP camera with incredible zoom capabilities
Long battery life with fast charging
S-Pen support is unique and useful

Cons:
Bulky and heavy—not great for one-handed use
Bloatware still exists in One UI
Expensive compared to competitors

"""
        
result=model.invoke(prompt)

raw_text = result.content[0]["text"]
data = json.loads(raw_text)

print(data)

