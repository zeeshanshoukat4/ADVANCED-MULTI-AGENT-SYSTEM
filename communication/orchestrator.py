from agents.planner import planner_agent
from agents.worker import worker_agent
from agents.reviewer import reviewer_agent

def run_multi_agent(user_input):
    print("\n🧠 Planner Running...")
    plan = planner_agent(user_input)
    print("Planner Output:", plan)

    print("\n⚙️ Worker Running...")
    work = worker_agent(plan)
    print("Worker Output:", work)

    print("\n🔍 Reviewer Running...")
    review = reviewer_agent(work)
    print("Final Output:", review)

    return review
