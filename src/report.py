import json
from datetime import datetime


class ReportGenerator:

    def __init__(self, quality_report, cleaning_log):

        self.quality_report = quality_report
        self.cleaning_log = cleaning_log

    # -----------------------------------------
    # Create HTML
    # -----------------------------------------

    def create_html(self):

        before = self.quality_report["before"]
        after = self.quality_report["after"]

        improvement = self.quality_report[
            "improvement"
        ]

        generated_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        html = f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<title>
Automated Data Cleaning Report
</title>

<style>

body {{
    font-family: Arial, sans-serif;
    margin: 40px;
    background: #f5f7fa;
}}

h1 {{
    text-align: center;
}}

h2 {{
    margin-top: 30px;
}}

.container {{
    max-width: 1000px;
    margin: auto;
    background: white;
    padding: 30px;
    border-radius: 10px;
}}

.cards {{
    display: flex;
    gap: 20px;
}}

.card {{
    flex: 1;
    padding: 20px;
    background: #f1f3f5;
    border-radius: 8px;
    text-align: center;
}}

.score {{
    font-size: 32px;
    font-weight: bold;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
}}

th, td {{
    border: 1px solid #ddd;
    padding: 10px;
    text-align: left;
}}

th {{
    background: #eee;
}}

.good {{
    font-weight: bold;
}}

.log {{
    margin-top: 10px;
    padding: 10px;
    background: #f8f9fa;
    border-radius: 5px;
}}

.footer {{
    margin-top: 30px;
    color: #666;
    text-align: center;
}}

</style>

</head>

<body>

<div class="container">

<h1>
Automated Data Cleaning Report
</h1>

<p>
Generated: {generated_time}
</p>


<h2>Dataset Summary</h2>

<table>

<tr>
<th>Metric</th>
<th>Before</th>
<th>After</th>
</tr>

<tr>
<td>Rows</td>
<td>{before["rows"]}</td>
<td>{after["rows"]}</td>
</tr>

<tr>
<td>Columns</td>
<td>{before["columns"]}</td>
<td>{after["columns"]}</td>
</tr>

<tr>
<td>Missing Values</td>
<td>{before["missing_values"]}</td>
<td>{after["missing_values"]}</td>
</tr>

<tr>
<td>Duplicate Rows</td>
<td>{before["duplicates"]}</td>
<td>{after["duplicates"]}</td>
</tr>

</table>


<h2>Data Quality</h2>

<div class="cards">

<div class="card">

<p>Before Cleaning</p>

<div class="score">
{before["quality_score"]}
</div>

<p>/ 100</p>

</div>


<div class="card">

<p>After Cleaning</p>

<div class="score">
{after["quality_score"]}
</div>

<p>/ 100</p>

</div>


<div class="card">

<p>Improvement</p>

<div class="score">
+{improvement}
</div>

<p>points</p>

</div>

</div>


<h2>Cleaning Operations</h2>

"""

        for item in self.cleaning_log:

            operation = item.get(
                "operation",
                "Unknown operation"
            )

            html += f"""
<div class="log">

<strong>
{operation}
</strong>

<pre>
{json.dumps(item, indent=2)}
</pre>

</div>
"""

        html += """

<h2>Summary</h2>

<p class="good">

The automated cleaning pipeline completed
successfully.

The dataset was checked for duplicate records,
missing values, invalid values, inconsistent
categories, outliers and potential anomalies.

</p>


<div class="footer">

Automated Data Cleaning Tool

</div>

</div>

</body>

</html>
"""

        return html

    # -----------------------------------------
    # Save HTML report
    # -----------------------------------------

    def save_html(self, filename):

        html = self.create_html()

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(html)

        return filename