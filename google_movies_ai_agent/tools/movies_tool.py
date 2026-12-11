from services.movies_service import MoviesService 

ms = MoviesService()

def searchMoviesByName(query : str):
    print(f"Calling searchMoviesByName tool for {query}")
    return ms.searchMoviesByName(query=query)

def searchMoviesByCategoryId(categoryId : str):
    print(f"Calling searchMoviesByCategoryId tool for {categoryId}")
    return ms.searchMoviesByCategoryId(categoryId=categoryId)

def getMovieDetails(productId : str):
    print(f"Calling getMovieDetails tool {productId}")
    return ms.getMovieDetails(productId=productId)

def getGoogleMovieCategoryIds():
    print(f"Calling getGoogleMovieCategoryIds tool")
    return ms.getGoogleMovieCategoryIds()

def getTools():
    tools = []
    tools.append(searchMoviesByCategoryId)
    tools.append(searchMoviesByName)
    tools.append(getMovieDetails)
    tools.append(getGoogleMovieCategoryIds)
    return tools 