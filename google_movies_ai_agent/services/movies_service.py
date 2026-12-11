from services.base_http_client import BaseHTTPClient 
import os 
from dotenv import load_dotenv 
from typing import Dict 

load_dotenv()

class MoviesService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]

    def _handleError(self, message : str):
        print("Error", message)
        return {
            "status": "error",
            "message": message 
        }

    def _getResults(self, response : Dict):
        results = []
        if "organic_results" in response:
            organicResults = response["organic_results"]
            results = [organicResult["items"] for organicResult in organicResults if "title" in organicResult and  organicResult["title"] == "Movies"]
        return results 

    def searchMoviesByName(self, query : str):
        try:
            qpParams = {
                "q": query,
                "engine": "google_play_movies",
                "api_key": self.apiKey 
            }
            response = self.client.getCall("search", qpParams = qpParams)
            return self._getResults(response=response)
        except Exception as e:
            return self._handleError(str(e))

    def searchMoviesByCategoryId(self, categoryId : str):
        try:
            qpParams = {
                "movies_category": categoryId, 
                "engine": "google_play_movies",
                "api_key": self.apiKey
            }
            response = self.client.getCall("search", qpParams=qpParams)
            return self._getResults(response=response)
        except Exception as e:
            return self._handleError(e)