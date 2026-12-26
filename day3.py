import json

pages = [
    {"number": 1, "content": "Introduction to Physics"},
    {"number": 2, "content": "Newton's Laws of Motion"},
    {"number": 3, "content": "Energy and Work"},
    {"number": 4, "content": "Newton and Gravity"},
    {"number": 5, "content": "السلام عليكم ورحمة الله وبركاته"}
]

def save_pages(pages, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(pages, file, ensure_ascii=False, indent=4)

save_pages(pages, "pages.json")


def load_pages(filename):
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            print(f"File not found: {filename}")
            return []

# loaded = load_pages("pages.json")
# print(len(loaded))
# print(loaded[4]["content"]) 
# load_pages("missing.json")

# missing = load_pages("missing.json")
# print(len(missing))
# print("Still running")

####################################
def search_pages(pages, keyword):
    results = []
    for page in pages:
        if keyword.lower() in page["content"].lower():
            results.append(page)
    return results


def show_results(results):
    if not results:
        print("No results found.")
    else:
        for page in results:
            print(f"Page {page['number']}: {page['content']}")


keyword = input("Enter a keyword to search for: ")

pages = load_pages("pages.json")
search = search_pages(pages, keyword)
show_results(search)
