from config import model

def worker_agent(task_data):
    prompt = f"""
    You are a WORKER AGENT.

    Execute the task below:

    {task_data}

    Provide result only.
    """

    response = model.generate_content(prompt)
    return response.text
