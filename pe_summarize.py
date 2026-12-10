from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
que=input("Enter the question ")

res=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role":"system",
    "content":"Hi,you are an experienced teacher you want to clarify the doubts of the students who are the under graduate and answer them properly and easily to understand"
        },{
        "role":"user",
        "content":que
    }]
)
print("The output is: ")
# print(res)
print(res.choices[0].message.content)


