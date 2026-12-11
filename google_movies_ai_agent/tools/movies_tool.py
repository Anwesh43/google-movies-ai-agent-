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

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Written html to {fileName}"
    }

def getTools():
    tools = []
    tools.append(searchMoviesByCategoryId)
    tools.append(searchMoviesByName)
    tools.append(getMovieDetails)
    tools.append(getGoogleMovieCategoryIds)
    tools.append(writeHTML)
    return tools 