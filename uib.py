from lighthouse_ci import LighthouseCI
import pandas as pd

urls = ['https://livehindustan.com', 'https://jagran.com']
results = []
for url in urls:
    report = LighthouseCI(url, form_factor='mobile').run()
    results.append({'URL': url, 'Performance': report['categories']['performance']['score'], 'Accessibility': report['categories']['accessibility']['score']})

df = pd.DataFrame(results)
print(df.to_markdown())
