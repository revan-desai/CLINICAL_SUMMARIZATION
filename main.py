import subprocess
import json

patient_text = """
John Doe Age: 54 Date: 2025-09-27 The patient presents with persistent chest pain and shortness of breath. After ECG and blood tests, the diagnosis is confirmed as acute myocardial infarction. The treatment plan includes aspirin, beta-blockers, and immediate admission for angioplasty. Follow-up is scheduled in 2 weeks to monitor recovery and assess cardiac function.
"""

prompt = f"""
Extract patient name, diagnosis, treatment, follow-up from the text below and output as JSON:

Patient Notes:
{patient_text}

JSON:
"""

# Run the Ollama CLI locally and pass the prompt as stdin
process = subprocess.Popen(
    ['ollama', 'run', 'gemma3:1b'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send the prompt to the process and get output
stdout, stderr = process.communicate(input=prompt)

if stderr:
    print("Error:", stderr)
else:
    try:
        # Try to parse JSON output
        data = json.loads(stdout)
        print(json.dumps(data, indent=2))
    except json.JSONDecodeError:
        print("Failed to parse JSON. Raw output:")
        print(stdout)
