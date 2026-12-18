
from prompts import (
    classify_sentiment,
    classify_category,
    extract_entities,
    extract_dates,
    generate_email,
    summarize_text,
    step_by_step_analysis,
    pros_and_cons,
    write_python_function,
    explain_code
)

prompts = [
    classify_sentiment("I love this product"),
    classify_category("The phone is not working", ["Technology", "Health", "Finance"]),
    extract_entities("John lives in Lagos", ["Person", "Location"]),
    extract_dates("Our meeting is on 20 December 2026"),
    generate_email("Request a meeting", "My supervisor", "Professional"),
    summarize_text("Artificial intelligence helps computers perform tasks that normally require human intelligence."),
    step_by_step_analysis("What is 10 multiplied by 5?"),
    pros_and_cons("Working remotely"),
    write_python_function("Add two numbers", "add_numbers"),
    explain_code("print('Hello World')")
]

for number, prompt in enumerate(prompts, start=1):
    print(f"\n--- PROMPT {number} ---")
    print(prompt)

print("\nAll 10 prompt templates tested successfully!")
