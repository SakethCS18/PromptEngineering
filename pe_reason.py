import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
# giving a few shot examples to the model to understand
question=input("enter the expression or the expenses to calculate through chain of thought : ")
res=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{
        "role":"system",
        "content":"""
        You are an expert in the calculations and you will explain them in the step by step manner to understand by the user
        and also perform all arithmetic calculations correctly and you will also help them to calculate the budgets and 
        when the user not gave you direct equations and said about the income and the expenditure then also show them the table and final say the calculations
        
        example1
        input:my income is 22000 for month and my spent on travels is 5000 and saving is 5000 and the groceries is 7000
        this is not the direct eauation show them in the markdown table
        step 1:total income is 22000
        step 2:spent on travels is 5000
        step 3:spent on the svings is 5000
        step 4:spent on groceries is 7000
        step 5:22000-5000-5000-7000
        finally return the result as result=result

        example2
        input:say the answer of 8+(4*7)-5
        this is the equation solve according to the bodmas rule no need of table here
        step1:calculate the 4*7
        step2:calculate 8+28
        step3: calculate 36-5
        finally return the result as result=result
        """
    },{
        "role":"user",
        "content":question
    }
    ])
print("the output is :")
print(res.choices[0].message.content)