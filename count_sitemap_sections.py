import xml.etree.ElementTree as ET
from collections import defaultdict
import requests
import sys

def count_urls_by_section(sitemap_url):
    try:
        response = requests.get(sitemap_url)
        response.raise_for_status()
        xml_content = response.text
    except Exception as e:
        print(f"Error fetching sitemap: {e}")
        return {}

    try:
        root = ET.fromstring(xml_content)
    except Exception as e:
        print(f"Error parsing XML: {e}")
        return {}

    section_counts = defaultdict(int)
    for url_elem in root.findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url'):
        loc_elem = url_elem.find('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
        if loc_elem is not None:
            url = loc_elem.text
            parts = url.split('/')
            if len(parts) > 3:
                section = '/' + parts[3] + '/'
                section_counts[section] += 1
    return dict(section_counts)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python count_sitemap_sections.py <sitemap_url>")
        sys.exit(1)
    sitemap_url = sys.argv[1]
    result = count_urls_by_section(sitemap_url)
    print("\nSection-wise URL counts:")
    for section, count in sorted(result.items()):
        print(f"{section}: {count}")
