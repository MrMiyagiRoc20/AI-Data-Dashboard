import pandas as pd
import openai

openai.api_key = "YOUR_API_KEY"

file = input("Enter CSV file path: ")
df = pd.read_csv(file)

print(df.head())

question = input("Ask a question about your data: ")

prompt = f"""
Here is data:

{df.head().to_string()}

Answer this question:
{question}
"""

response = openai.ChatCompletion.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}]
)

print(response['choices'][0]['message']['content'])
