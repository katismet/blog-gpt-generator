from fastapi import FastAPI

from pydantic import BaseModel

from openai import OpenAI

import os



app = FastAPI()



client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



class Topic(BaseModel):

    topic: str



def generate_post(topic: str) -> str:

    system_prompt = (

        "Ты — автор постов для соцсетей. Пиши живым, понятным языком, "

        "структурируй текст абзацами, без воды."

    )



    user_prompt = (

        f"Напиши пост на тему: «{topic}».\n"

        f"- Объём: 800–1200 символов.\n"

        f"- Без эмодзи.\n"

        f"- Сделай 2–3 подзаголовка.\n"

        f"- В конце добавь мягкий вывод."

    )



    response = client.chat.completions.create(

        model="gpt-4o-mini",

        messages=[

            {"role": "system", "content": system_prompt},

            {"role": "user", "content": user_prompt},

        ],

        max_tokens=600,

    )



    return response.choices[0].message.content.strip()



@app.post("/generate-post")

def generate(data: Topic):

    post = generate_post(data.topic)

    return {"post": post}



@app.get("/")

def root():

    return {"status": "ok"}

