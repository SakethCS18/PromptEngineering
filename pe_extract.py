import os 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY"))

question=input("enter the sentences : ")

res=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{
"role":"system",
"content":"""
you are an expert in the extract the text so extract only the fields which is givven below from the given sentences
name,marks,class 
and return each student information in the json format and also if there is anything not mentioned please keep it as the unfound
"""
    },
    {
        "role":"user",
   "content":question     
    }]
)
print("The output is : ")
print(res.choices[0].message.content)














