from agents.google_movies_ai_agent import analyseMoviesFromGooglePlay
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = sys.argv[1:]
    asyncio.run(analyseMoviesFromGooglePlay(prompt=prompt))