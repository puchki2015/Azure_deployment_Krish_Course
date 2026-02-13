import os
from openai import AzureOpenAI

endpoint = "https://brand-guardain-openai.cognitiveservices.azure.com/"
model_name = "gpt-4o-mini"
deployment = "gpt-4o-mini"

subscription_key = "BV7WaqYmNho0v1k2Sq5eJZBcM4TP0OOuB3IfwgLouPA8d6JFQ1DkJQQJ99CBACYeBjFXJ3w3AAAAACOG0g0L"
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=subscription_key,
)

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant.",
        },
        {
            "role": "user",
            "content": "I am going to Paris, what should I see?",
        }
    ],
    max_tokens=4096,
    temperature=1.0,
    top_p=1.0,
    model=deployment
)

print(response.choices[0].message.content)