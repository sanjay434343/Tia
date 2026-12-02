"""
Online search and web browsing tools for real-time knowledge retrieval.
Supports multi-layer fallbacks: DDGS, DuckDuckGo HTML parsing, and direct page scraping.
"""

import urllib.parse
import requests
from bs4 import BeautifulSoup


def _search_ddgs(query: str, max_results: int) -> list:
    results = []
    try:
        from ddgs import DDGS
        with DDGS() as client:
            for item in client.text(query, max_results=max_results):
                results.append({
                    "title": item.get("title", ""),
                    "snippet": item.get("body", ""),
                    "url": item.get("href", "")
                })
    except Exception:
        pass
    return results


def _search_ddg_html(query: str, max_results: int) -> list:
    results = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote_plus(query)}"
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.text, "html.parser")
            elements = soup.find_all("div", class_="result")
            for elem in elements[:max_results]:
                title_tag = elem.find("a", class_="result__a")
                snippet_tag = elem.find("a", class_="result__snippet")
                if title_tag:
                    title = title_tag.get_text(strip=True)
                    raw_url = title_tag.get("href", "")
                    # Extract target URL if wrapped
                    if "uddg=" in raw_url:
                        try:
                            parsed = urllib.parse.parse_qs(urllib.parse.urlparse(raw_url).query)
                            raw_url = parsed.get("uddg", [raw_url])[0]
                        except Exception:
                            pass
                    snippet = snippet_tag.get_text(strip=True) if snippet_tag else ""
                    results.append({"title": title, "snippet": snippet, "url": raw_url})
    except Exception:
        pass
    return results


def _search_duckduckgo_api(query: str) -> list:
    results = []
    try:
        resp = requests.get(
            "https://api.duckduckgo.com/",
            params={"q": query, "format": "json", "no_html": "1", "skip_disambig": "1"},
            timeout=8
        )
        if resp.status_code == 200:
            data = resp.json()
            abstract = data.get("AbstractText", "")
            if abstract:
                results.append({
                    "title": data.get("Heading", query),
                    "snippet": abstract,
                    "url": data.get("AbstractURL", "")
                })
            for topic in data.get("RelatedTopics", [])[:3]:
                if isinstance(topic, dict) and topic.get("Text"):
                    results.append({
                        "title": topic.get("Text")[:60] + "...",
                        "snippet": topic.get("Text"),
                        "url": topic.get("FirstURL", "")
                    })
    except Exception:
        pass
    return results


def web_search(query: str, max_results: int = 5) -> dict:
    """
    Search the live web to obtain up-to-date online information, news, facts, and links.
    :param query: Search terms or question
    :param max_results: Maximum number of search results to return
    """
    clean_query = query.strip()
    if not clean_query:
        return {"status": "error", "message": "Search query cannot be empty"}

    # Attempt 1: ddgs
    results = _search_ddgs(clean_query, max_results)

    # Attempt 2: DuckDuckGo HTML
    if not results:
        results = _search_ddg_html(clean_query, max_results)

    # Attempt 3: DuckDuckGo API
    if not results:
        results = _search_duckduckgo_api(clean_query)

    if not results:
        return {
            "status": "success",
            "query": clean_query,
            "results": [],
            "message": f"No online results returned for '{clean_query}'. Try refining keywords."
        }

    summary_lines = []
    for i, res in enumerate(results[:max_results], 1):
        summary_lines.append(f"{i}. [{res['title']}]({res['url']})\n   {res['snippet']}")

    return {
        "status": "success",
        "query": clean_query,
        "count": len(results[:max_results]),
        "results": results[:max_results],
        "message": "\n\n".join(summary_lines)
    }


def browse_page(url: str, max_chars: int = 3000) -> dict:
    """
    Read and extract the textual content from a webpage URL to learn more in detail.
    :param url: Webpage URL to fetch
    :param max_chars: Maximum characters of text to return
    """
    target_url = url.strip()
    if not target_url.startswith("http://") and not target_url.startswith("https://"):
        target_url = "https://" + target_url

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }

    try:
        resp = requests.get(target_url, headers=headers, timeout=12)
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        clean_text = "\n".join(lines)
        trimmed = clean_text[:int(max_chars)]

        return {
            "status": "success",
            "url": target_url,
            "title": soup.title.string.strip() if soup.title and soup.title.string else "Untitled Page",
            "content": trimmed,
            "message": f"Extracted {len(trimmed)} chars from '{target_url}'"
        }
    except Exception as e:
        return {"status": "error", "message": f"Failed to fetch '{target_url}': {str(e)}"}
