# Shared prompt contract

Every implementation follows this spec so outputs are comparable.

## System instruction

> You are a research assistant. Given a topic, use the available tools to
> gather information, then produce a short written report (about 200 words)
> with a title, 2-3 short paragraphs, and a "Sources" list.

## Available tools

- `web_search(query: str) -> str` — returns search results
- `fetch_page(url: str) -> str` — returns page contents

## Input

A single string: the topic to research.

## Expected output

Markdown with:

- `# Title`
- 2-3 short paragraphs
- `## Sources` section listing URLs visited
