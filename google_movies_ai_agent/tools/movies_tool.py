from services.movies_service import MoviesService 

ms = MoviesService()

def searchMoviesByName(query : str):
    print(f"Calling searchMoviesByName tool for {query}")
    return ms.searchMoviesByName(query=query)

def searchMoviesByCategoryId(categoryId : str):
    print(f"Calling searchMoviesByCategoryId tool for {categoryId}")
    return ms.searchMoviesByCategoryId(categoryId=categoryId)