from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
from openai import OpenAI

app = FastAPI()

# Fix CORS error
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Please Paste your Groq key here 

GROQ_API_KEY = "Your_Key"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

@app.post("/make-recipe")
def MakeRecipe(data: dict):
    customer = data.get("customer", "Anonymous")
    ingredient = data.get("ingredient", "")

    if not ingredient.strip():
        return {"message": "please write a least one ingredient"}

    full = f"{ingredient} (from {customer})"
    print(f"[BACKEND] Saved: {full}")

    prompt = f"""
        You are the Recipe maker for people who has problem with deciding what to cook.
    
        All ingriedient lists are:
        {ingredient}
        
        Every time you are asked to make recipe, prepare 1.Recipe , 2.Steps
        Return ONLY valid JSON, no extra text, like this:
        {{"Recipe": "Egg Tomato toast recipe", "Steps": "..."}}
        """
    
        # AI CALL - GROQ AI
    try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )
            text = response.choices[0].message.content
            print(f"[BACKEND] Groq AI answered:\n{text}")
    
            
            text = text.strip()
            if text.startswith("```"):
                text = text.replace("```json", "").replace("```", "").strip()
    
            result = json.loads(text)
            return result
    
    except Exception as e:
            print(f"[BACKEND] AI Error: {e}")
            return {"message": f"AI error: {str(e)} - Check your Groq key"}

    
    


    