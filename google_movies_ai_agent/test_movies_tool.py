from tools.movies_tool import searchMoviesByCategoryId, searchMoviesByName
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")


if __name__ == "__main__":
    writeFile("test_movie_name_search.json", searchMoviesByName("coffee"))
    writeFile("test_movie_category_Search.json", searchMoviesByCategoryId("3"))