import os
from dotenv import load_dotenv
import google.generativeai as genai
from serpapi import GoogleSearch

# Load API keys securely from .env file
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

conversation_history = []

def get_weather_structured(location):
    query = f"weather in {location}"
    params = {"q": query, "api_key": SERPAPI_API_KEY, "num": 1}
    search = GoogleSearch(params)
    results = search.get_dict()
    weather_data = results.get('answer_box', {})
    fields = {
        'Temperature': weather_data.get('temperature'),
        'Condition': weather_data.get('condition'),
        'Humidity': weather_data.get('humidity'),
        'Wind': weather_data.get('wind'),
        'Precipitation': weather_data.get('precipitation'),
    }
    reply_lines = []
    for k, v in fields.items():
        if v:
            reply_lines.append(f"{k}: {v}")
    # Only show summary if something found
    if reply_lines:
        return f"Current weather in {location}:\n" + "\n".join(reply_lines)
    return "No detailed weather data found."

def get_real_time_answer(query):
    # Route weather queries to structured weather output
    if "weather" in query.lower():
        # Extract location from input
        city = query.lower().replace("weather in", "").strip()
        if not city:
            city = "Chennai"  # Fallback
        return get_weather_structured(city)
    # For other real-time queries
    params = {"q": query, "api_key": SERPAPI_API_KEY, "num": 1}
    search = GoogleSearch(params)
    results = search.get_dict()
    if 'answer_box' in results:
        abox = results['answer_box']
        return abox.get('answer') or abox.get('snippet')
    elif results.get('organic_results'):
        organic = results['organic_results']
        title = organic.get('title', '')
        snippet = organic.get('snippet', '')
        link = organic.get('link', '')
        return f"{title}\n{snippet}\n{link}".strip()
    return "No answer found."

def chat_with_gemini(user_input):
    conversation_history.append({"role": "user", "content": user_input})
    if "weather" in user_input.lower():
        realtime_data = get_real_time_answer(user_input)
        prompt = f"{realtime_data}"
    else:
        prompt = user_input
    # Gemini expects a sequence of strings (not dicts)
    turns = [msg["content"] for msg in conversation_history[-10:]] + [prompt]
    response = model.generate_content(turns)
    reply = response.text.strip()
    conversation_history.append({"role": "assistant", "content": reply})
    return reply

if __name__ == "__main__":
    print("Say 'exit' to stop chatting.\nAsk any question—including weather for any location.")
    while True:
        user_text = input("You: ")
        if user_text.lower().strip() == "exit":
            break
        reply = chat_with_gemini(user_text)
        reply = reply.replace("*", "")
        print("Gemini:", reply)