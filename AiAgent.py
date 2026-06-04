from openai import OpenAI

client = OpenAI(
    api_key=""
)

response = client.responses.create(
    model="gpt-5",
    input="Придумай 3 идеи для TikTok про космос"
)

print(response.output_text)