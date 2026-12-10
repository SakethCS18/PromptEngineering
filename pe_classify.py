import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
# giving a few shot examples to the model to understand
question=input("enter the sentence : ")
res=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{
        "role":"system",
        "content":"""
        You are an expert in the classification of the sentence as the labels the 
        labels are : positive,negative,neutral
        dont give the any explanation just give the answer: label

        example1:
        sentence1:the delivery was very fast
        answer:positive

        example2:
        sentence2:the quality of the product was worst
        answer:negative

        example3:
        sentence3:the delivery was very late but the quality of the product is very nice
        answer:neutral
        """
    },{
        "role":"user",
        "content":question
    }
    ])
print("the output is :")
print(res.choices[0].message.content)