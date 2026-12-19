import arxiv
from langchain_core.documents import Document


def fetch_arxiv_docs(query: str, max_results: int = 3) -> list[Document]:
    client = arxiv.Client()
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance,
    )

    docs = []
    for result in client.results(search):
        docs.append(
            Document(
                page_content=result.summary,
                metadata={
                    "Title": result.title,
                    "Authors": ", ".join(author.name for author in result.authors),
                    "Published": str(result.published.date()),
                    "entry_id": result.entry_id,
                },
            )
        )
    return docs


docs = fetch_arxiv_docs("Large Language Models", max_results=3)

for i, doc in enumerate(docs):
    print(f"Document {i + 1}:")
    print(f"Title: {doc.metadata.get('Title')}")
    print(f"Authors: {doc.metadata.get('Authors')}")
    print(f"Published: {doc.metadata.get('Published')}")
    print(f"URL: {doc.metadata.get('entry_id')}")
    print(f"Abstract: {doc.page_content[:300]}...")
    print("-" * 80)