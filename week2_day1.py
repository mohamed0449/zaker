from pypdf import PdfReader

def read_pdf(path):
    reader = PdfReader(path)
    pages = []
    for i, page in enumerate(reader.pages):
        pages.append({"number": i + 1, "content": page.extract_text()})
    return pages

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
            
pages = read_pdf("book.pdf")

results = search_pages(pages, "friction")
show_results(results)