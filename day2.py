book = {"title": "Physics", "year": 2020}
print(book["title"])

pages = [
    {"number": 1, "content": "Introduction to Physics"},
    {"number": 2, "content": "Newton's Laws of Motion"},
    {"number": 3, "content": "Energy and Work"},
    {"number": 4, "content": "Newton and Gravity"}
]
print(pages[1]["content"])

#########################################################################
def get_page_content(pages,number):
    for page in pages:
        if page["number"] == number:
            return page["content"]
    return None

print(get_page_content(pages, 2))
print(get_page_content(pages, 10))

def search_pages(pages, keyword):
    results = []
    for page in pages:
        if keyword.lower() in page["content"].lower():
            results.append(page)
    return results

print(search_pages(pages, "Newton"))
print(search_pages(pages, "Chemistry"))
print(search_pages(pages, "newton"))

def show_results(results):
    if not results:
        print("No results found.")
    else:
        for page in results:
            print(f"Page {page['number']}: {page['content']}")

show_results(search_pages(pages, "newton"))
show_results(search_pages(pages, "Chemistry"))