
# groq_config.py
from decouple import config
from agents import AsyncOpenAI, OpenAIChatCompletionsModel

key = config('GROQ_API_KEY')
base_url = config('BASE_URL_GROQ')

groq_client = AsyncOpenAI(api_key=key, base_url=base_url)


GROQ_MODEL = OpenAIChatCompletionsModel(
    model="openai/gpt-oss-safeguard-20b",
    openai_client=groq_client
)
