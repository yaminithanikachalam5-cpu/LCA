"""
Minimal report generator that renders an HTML report for a given LCA result.
Outputs an HTML file to disk.
"""
import os
from jinja2 import Template

REPORT_TEMPLATE = """
<!doctype html>
<html>
<head><meta charset="utf-8"/><title>LCA Report</title></head>
<body>
  <h1>LCA Report</h1>
  <h2>Score: {{ score }}</h2>
  <h3>Sums</h3>
  <ul>
    {% for k,v in sums.items() %}
    <li>{{ k }}: {{ v }}</li>
    {% endfor %}
  </ul>
  <h3>Means</h3>
  <ul>
    {% for k,v in means.items() %}
    <li>{{ k }}: {{ v }}</li>
    {% endfor %}
  </ul>
</body>
</html>
"""

def generate_html_report(lca_result: dict, out_path="lca_report.html"):
    tpl = Template(REPORT_TEMPLATE)
    html = tpl.render(
        score=lca_result.get("score"),
        sums=lca_result.get("sums", {}),
        means=lca_result.get("means", {})
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_path
