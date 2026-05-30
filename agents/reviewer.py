from config import model

def reviewer_agent(worker_output):
    prompt = f"""
    You are a REVIEWER AGENT.

    Check and improve the result:

    {worker_output}

    Final Answer:
    """

    response = model.generate_content(prompt)
    return response.text
