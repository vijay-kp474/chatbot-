from fastapi import FastAPI, Request
import uvicorn
import openai

# Initialize FastAPI app
app = FastAPI()

# Set your OpenAI API key
openai.api_key = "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"

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "")

    # Call GPT model
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",  # or "gpt-4"
        messages=[
            {"role": "system", "content": "You are a helpful chatbot."},
            {"role": "user", "content": user_message}
        ]
    )

    bot_reply = response["choices"][0]["message"]["content"]
    return {"reply": bot_reply}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
