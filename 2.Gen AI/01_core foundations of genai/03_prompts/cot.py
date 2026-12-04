# Chai of thought prompting
from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to the displayed to the user.)

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT", "content": "string" }

    Example: 
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN": "content": "Seems like user is interested in math problem" }
    PLAN: { "step": "PLAN": "content": "looking at the problem, we should solve this using BODMAS method" }
    PLAN: { "step": "PLAN": "content": "Yes, The BODMAS is correct thing to be done here" }
    PLAN: { "step": "PLAN": "content": "first we must multiply 3 * 5 which is 15" }
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 15 / 10" }
    PLAN: { "step": "PLAN": "content": "We must perform divide that is 15 / 10 = 1.5" }
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 1.5" }
    PLAN: { "step": "PLAN": "content": "Now finally lets perform the add 3.5" }
    PLAN: { "step": "PLAN": "content": "Great, we have solved and finally left with 3.5 as ans" }
    OUTPUT: { "step": "OUTPUT": "content": "3.5" }
    
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey, write a code to add n numbers in js"},
        # Manually keep adding messages to History
        {"role": "assistant", "content": json.dumps({ "step": "START", "content": "User wants a JavaScript function to add n numbers." })},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "To create a function that adds n numbers, we will need to use a loop or a built-in function to accumulate the sum."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "We can use a for loop to iterate through the array of numbers and keep adding them to a sum variable."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "We should define a function named 'addNumbers' that takes an array as an argument and returns the total sum."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Inside the function, initialize a sum variable to 0, then use a for loop to go through each number in the array."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "In the loop, add each number to the sum variable. Finally, return the sum after the loop ends."})}
    ]
)

print(response.choices[0].message.content)