import xml.etree.ElementTree as ET
from collections import defaultdict
import sys
import os
import csv

def count_urls_by_section(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            xml_content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return {}

    # Register namespaces for parsing
    ns = {
        'default': 'https://www.sitemaps.org/schemas/sitemap/0.9',
        'news': 'http://www.google.com/schemas/sitemap-news/0.9'
    }

    try:
        root = ET.fromstring(xml_content)
    except Exception as e:
        print(f"Error parsing XML: {e}")
        return {}

    section_counts = defaultdict(int)
    # Compatible with <urlset> root (news XML) and <url> child tags
    for url_elem in root.findall('default:url', ns):
        loc_elem = url_elem.find('default:loc', ns)
        if loc_elem is not None:
            url = loc_elem.text
            # Extract the section after domain as before
            parts = url.split('/')
            if len(parts) > 3:
                section = '/' + parts[3] + '/'
                section_counts[section] += 1
    return dict(section_counts)

def save_csv(result, out_file):
    with open(out_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Section', 'URL Count'])
        for section, count in sorted(result.items()):
            writer.writerow([section, count])

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python count_sitemap_sections_csv.py <local_xml_file>")
        sys.exit(1)
    file_path = sys.argv[1]
    result = count_urls_by_section(file_path)
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    out_file = f"{base_name}_results.csv"
    save_csv(result, out_file)
    print(f"Results saved to {out_file}")
