"""
Shared mock tools used by all framework examples.

Stubbed on purpose: the point of this repo is to compare framework code,
not to build a real research agent. Replace with Tavily / Serper / httpx
for a real-world version.
"""

FAKE_SEARCH_RESULTS = {
    "default": [
        {"title": "Topic overview", "url": "https://example.com/overview",
         "snippet": "A general introduction to the topic, its history and significance."},
        {"title": "Recent developments", "url": "https://example.com/recent",
         "snippet": "Key advances and news items from the past year."},
        {"title": "Expert perspectives", "url": "https://example.com/experts",
         "snippet": "Commentary from researchers and practitioners in the field."},
    ],
}

FAKE_PAGE_CONTENT = {
    "https://example.com/overview": (
        "This page covers the fundamentals. Background, core concepts, "
        "and why the topic matters. Written in an accessible style for "
        "a general audience."
    ),
    "https://example.com/recent": (
        "The last 12 months have seen several notable developments, "
        "including new research findings, industry announcements, "
        "and shifts in public attention."
    ),
    "https://example.com/experts": (
        "Experts generally agree on the broad picture but disagree on "
        "implications. Key open questions involve methodology, scale, "
        "and long-term impact."
    ),
}


def web_search(query: str) -> str:
    """Search the web for information about a query. Returns a list of results
    with title, url, and snippet."""
    results = FAKE_SEARCH_RESULTS["default"]
    lines = [f"Search results for: {query}\n"]
    for r in results:
        lines.append(f"- {r['title']} ({r['url']})\n  {r['snippet']}")
    return "\n".join(lines)


def fetch_page(url: str) -> str:
    """Fetch the contents of a web page given its URL."""
    return FAKE_PAGE_CONTENT.get(
        url, f"(No content available for {url})"
    )
