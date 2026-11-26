# AI Recipe Maker
AI app that makes a recipe from your ingredients.

## How It Works
1. Type your name + ingredients
2. Frontend sends {customer, ingredient} to /make-recipe
3. Backend sends ingredients to Groq AI
4. AI returns {Recipe, Steps}
5. Frontend shows Recipe + Steps

## Tech: Python FastAPI + Groq AI + HTML/JS