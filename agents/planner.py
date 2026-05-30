from config import model

def planner_agent(user_input):
    prompt = f"""
    You are a PLANNER AGENT.

    Your job:
    - Understand the user request
    - Break it into a task

    Output STRICT JSON:
    {{
        "task": "",
        "instructions": ""
    }}

    User Input: {user_input}
    """

    response = model.generate_content(prompt)
    return response.text
