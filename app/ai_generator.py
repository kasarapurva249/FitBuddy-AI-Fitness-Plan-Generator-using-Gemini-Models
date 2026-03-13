import google.generativeai as genai

genai.configure(api_key="AIzaSyA8JdiD3_PJEFzU4ciu7mTOr_XKAHPJV6Q")

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_plan(data):

    prompt = f"""
    Create a structured 7 day workout plan.

    Name: {data.name}
    Age: {data.age}
    Weight: {data.weight}
    Goal: {data.goal}
    Intensity: {data.intensity}

    Give day wise workouts.
    """

    response = model.generate_content(prompt)

    return response.text