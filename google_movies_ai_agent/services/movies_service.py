from services.base_http_client import BaseHTTPClient 
import os 
from dotenv import load_dotenv 
from typing import Dict 
import json 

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
        keys = ["product_id", "title", "price"]
        if "organic_results" in response:
            organicResults = response["organic_results"]
            movieResults = [organicResult["items"] for organicResult in organicResults if "title" in organicResult and  organicResult["title"] == "Movies"]
            for movieResult in movieResults[0]:
                obj = {}
                for key in keys:
                    if key in movieResult:
                        obj[key] = movieResult[key]
                results.append(obj)
        return results 

    def _getResultsForCategory(self, response : Dict):
        results = []
        keys = ["product_id", "title", "price"]
        if "top_charts" in response:
            for data in response["top_charts"]:
                obj = {}
                for key in keys:
                    if key in data:
                        obj[key] = data[key]
                results.append(obj)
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
                "hl": "en",
                "gl": "us",
                "api_key": self.apiKey
            }
            response = self.client.getCall("search", qpParams=qpParams)
            return self._getResultsForCategory(response=response)
        except Exception as e:
            return self._handleError(e)

    def getMovieDetails(self, productId : str):
        try:
            qpParams = {
                "api_key": self.apiKey,
                "engine": "google_play_product",
                "product_id": productId,
                "store": "movies" 
            }
            response = self.client.getCall("search", qpParams=qpParams)
            result = {}
            keys = ["product_info", "rating", "ratings"]
            for key in keys:
                if key in response:
                    result[key] = response[key]
            #print("Result", result)
            return result 
        except Exception as e:
            return self._handleError(e)

    def getGoogleMovieCategoryIds(self):
        resultMap = []
        try:
            with open("google-play-movies-categories.json", "r") as f:
                dataStr = f.read()
                data = json.loads(dataStr)
                for k, v in data.items():
                    obj = {}
                    if "category" in v:
                        obj = {
                            "id": k, 
                            "category": v["category"]
                        }
                    elif "section" in v:
                        obj = {
                            "id": k,
                            "category": v["section"]
                        }
                    resultMap.append(obj)
            return resultMap 
        except Exception as e:
            return self._handleError(e)