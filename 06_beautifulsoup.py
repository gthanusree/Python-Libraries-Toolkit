"""Beautiful Soup: parsing HTML.
Use case: extracting information from HTML pages.
Install: pip install beautifulsoup4
"""
from bs4 import BeautifulSoup

html = """
<html><body>
  <h1>Python Toolkit</h1>
  <p class="intro">Learning useful libraries.</p>
  <a href="https://python.org">Python</a>
</body></html>
"""
soup = BeautifulSoup(html, "html.parser")
print("Heading:", soup.h1.get_text())
print("Paragraph:", soup.select_one(".intro").get_text())
print("Link:", soup.a["href"])
