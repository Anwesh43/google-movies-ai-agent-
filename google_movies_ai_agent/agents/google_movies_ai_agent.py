from pydantic_ai import Agent 
from dotenv import load_dotenv 
from tools.movies_tool import getTools
from prompts.movie_prompt import SYSTEM_PROMPT

agent = Agent(
    model = 'openai:gpt-5.2',
    system_prompt = SYSTEM_PROMPT,
    tools = getTools()
)

async def analyseMoviesFromGooglePlay(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')