import ollama
import json

# ==============================
# AI Task Planner Agent
# ==============================

SYSTEM_PROMPT = """
You are an expert productivity AI agent.

Your job is to convert an unstructured list of tasks into a prioritized daily schedule.

Priority Rules:
P0 = Critical (Urgent bugs, deadlines)
P1 = High (Important project work)
P2 = Medium (Routine work, emails)
P3 = Low (Learning, reading)

IMPORTANT:
Return ONLY valid JSON.
Do NOT write explanations.
Do NOT write markdown.
Do NOT write ```json.
The first character must be {
The last character must be }

Format:

{
  "schedule":[
    {
      "task":"Task Name",
      "priority":"P0",
      "estimated_minutes":30,
      "reasoning":"Reason"
    }
  ]
}
"""

# -----------------------------
# Sample Tasks
# -----------------------------

messy_tasks = """
Finish DSA problems.

Prepare for ValueMomentum interview.

Reply to HR email.

Read LangGraph documentation.

Fix bug in my AI project.
"""

print("\n🤖 AI Agent is thinking...\n")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": messy_tasks
        }
    ],
    options={
        "temperature": 0.1
    }
)

raw_output = response["message"]["content"]

# -----------------------------
# Extract JSON safely
# -----------------------------

start = raw_output.find("{")
end = raw_output.rfind("}") + 1

json_text = raw_output[start:end]

try:

    plan = json.loads(json_text)

    print("==============================")
    print("📅 TODAY'S OPTIMIZED SCHEDULE")
    print("==============================\n")

    for task in plan["schedule"]:

        print(f"Task      : {task['task']}")
        print(f"Priority  : {task['priority']}")
        print(f"Time      : {task['estimated_minutes']} Minutes")
        print(f"Reason    : {task['reasoning']}")
        print("-" * 40)

except Exception as e:

    print("❌ Error parsing JSON")
    print(e)

    print("\nRaw Output:\n")
    print(raw_output)