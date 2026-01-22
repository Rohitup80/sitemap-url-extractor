import subprocess
import json
import pandas as pd
from urllib.parse import urlparse

def run_lighthouse_mobile(url):
    """Run Lighthouse mobile audit via CLI"""
    cmd = [
        'lhci', 'autorun',
        '--url=' + url,
        '--preset=ci',
        '--formFactor=mobile',
        '--screenEmulation.mobile=true',
        '--output=json'
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            # Parse JSON output (simplified)
            data = json.loads(result.stdout)
            return {
                'URL': url,
                'Performance': data[0]['categories']['performance']['score'] * 100,
                'Accessibility': data[0]['categories']['accessibility']['score'] * 100,
                'SEO': data[0]['categories']['seo']['score'] * 100,
                'LCP': data[0]['audits']['largest-contentful-paint']['displayValue']
            }
    except:
        pass
    return {'URL': url, 'Performance': 0, 'Accessibility': 0, 'SEO': 0, 'LCP': 'Error'}

# Your news sites
urls = [
    'https://www.livehindustan.com/',
    'https://www.jagran.com/',
    'https://www.amarujala.com/',
    'https://navbharattimes.indiatimes.com/'
]

results = [run_lighthouse_mobile(url) for url in urls]
df = pd.DataFrame(results)
print(df.to_markdown(index=False))
