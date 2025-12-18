from tools.web_search import web_search

print("Testing web_search...")
try:
    result = web_search.invoke("latest match score")
    print("Result:", result)
except Exception as e:
    print("Error:", e)
