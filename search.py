import ollama
from ddgs import DDGS
def summarize_results(results):
    print("\nGenerating AI summary...\n")

    search_text = ""

    for result in results:
        search_text += (
            f"Title: {result['title']}\n"
            f"Description: {result['body']}\n\n"
        )

    try:
        response = ollama.chat(
            model="qwen2.5:1.5b",
            messages=[
                {
                    "role": "user",
                    "content": (
                        "Summarize these search results clearly. "
                        "Avoid repetition. "
                        "Use only provided information.\n\n"
                        + search_text
                    )
                }
            ]
        )

        print("===== AI SUMMARY =====")
        print(response["message"]["content"])

    except Exception as e:
        print("AI summarisation failed.")
        print(f"Error: {e}")
def search_web(query):
    print("\nSearching the web...\n")

    try:
        results = DDGS().text(query, max_results=5)

    except Exception as e:
        print(f"Search error: {e}")
        return
    if not results:
        print("No results found.")
        return

    for i, result in enumerate(results, start=1):
        print(f"\n{'=' * 55}")
        print(f"RESULT {i}")
        print(f"Title: {result['title']}")
        print(f"Link: {result['href']}")
        print(f"Summary: {result['body']}")
    summarize_results(results)    

    print("\nSearch completed!")


print("===== MINI AI SEARCH ENGINE =====")

query = input("\nWhat would you like to search? ")

search_web(query)
