from fastapi import FastAPI, HTTPException, Request

from openai import OpenAI

import os



app = FastAPI()



client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))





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

async def generate(request: Request):

    """

    Принимает topic и из JSON, и из query, и из form.

    Работает с любым адекватным запросом от Zapier.

    """

    topic = None



    # 1. Пробуем JSON

    try:

        data = await request.json()

        if isinstance(data, dict):

            topic = data.get("topic")

    except Exception:

        data = None



    # 2. Если не нашли в JSON — пробуем query-параметр

    if topic is None:

        topic = request.query_params.get("topic")



    # 3. Если всё ещё пусто — ошибка

    if not topic:

        raise HTTPException(status_code=400, detail="topic is required")



    post = generate_post(topic)

    return {"post": post}





@app.get("/")

def root():

    return {"status": "ok"}
