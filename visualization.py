import json
import pandas as pd
from IPython.display import HTML, display

df = pd.read_csv('wage.csv').dropna(subset=['Median Earnings (USD)'])

viz1_df = df[(df['Race and ethnicity'] == 'All') & (df['Occupation Group'] != 'All Groups')]
data_json_1 = json.dumps(viz1_df.to_dict(orient='records'))

html_code_1 = f"""
<div id="viz1_container"></div>
<script src="https://d3js.org/d3.v7.min.js"></script>
<script>
(function() {{
    const data = {data_json_1};

    const margin = {{top: 40, right: 30, bottom: 120, left: 80}},
          width = 800 - margin.left - margin.right,
          height = 450 - margin.top - margin.bottom;

    const svg = d3.select("#viz1_container")
      .append("svg")
        .attr("width", width + margin.left + margin.right)
        .attr("height", height + margin.top + margin.bottom)
      .append("g")
        .attr("transform", `translate(${{margin.left}},${{margin.top}})`);

    const groups = Array.from(new Set(data.map(d => d["Occupation Group"])));
    const sexes = ["Men", "Women"];

    const x0 = d3.scaleBand().domain(groups).range([0, width]).padding(0.2);
    const x1 = d3.scaleBand().domain(sexes).range([0, x0.bandwidth()]).padding(0.05);

    const maxY = d3.max(data, d => d["Median Earnings (USD)"]);
    const y = d3.scaleLinear().domain([0, maxY * 1.1]).range([height, 0]);

    const color = d3.scaleOrdinal().domain(sexes).range(["#2b5c8f", "#d95f02"]);

    svg.append("g")
       .attr("transform", `translate(0,${{height}})`)
       .call(d3.axisBottom(x0))
       .selectAll("text")
         .attr("transform", "rotate(-30)")
         .style("text-anchor", "end");

    svg.append("g").call(d3.axisLeft(y).tickFormat(d => "$" + d3.format(",")(d)));

    svg.append("g")
      .selectAll("g")
      .data(groups)
      .join("g")
        .attr("transform", d => `translate(${{x0(d)}},0)`)
      .selectAll("rect")
      .data(d => sexes.map(sex => data.find(r => r["Occupation Group"] === d && r["Sex"] === sex)))
      .join("rect")
        .attr("x", d => x1(d["Sex"]))
        .attr("y", d => y(d["Median Earnings (USD)"]))
        .attr("width", x1.bandwidth())
        .attr("height", d => height - y(d["Median Earnings (USD)"]))
        .attr("fill", d => color(d["Sex"]));

    svg.append("text")
       .attr("x", width / 2)
       .attr("y", -15)
       .attr("text-anchor", "middle")
       .style("font-size", "16px")
       .style("font-weight", "bold")
       .text("Медіанний заробіток за статтю та групами професій (2021)");

    const legend = svg.append("g").attr("transform", `translate(${{width - 100}}, 0)`);
    sexes.forEach((sex, i) => {{
        legend.append("rect").attr("x", 0).attr("y", i * 20).attr("width", 15).attr("height", 15).attr("fill", color(sex));
        legend.append("text").attr("x", 20).attr("y", i * 20 + 12).text(sex === "Men" ? "Чоловіки" : "Жінки").style("font-size", "12px");
    }});
}})();
</script>
"""

display(HTML(html_code_1))
with open("serious_viz_1.html", "w", encoding="utf-8") as f:
    f.write(html_code_1)

viz2_df = df[df['Occupation Group'] == 'All Groups']
data_json_2 = json.dumps(viz2_df.to_dict(orient='records'))

html_code_2 = f"""
<div id="viz2_container"></div>
<script src="https://d3js.org/d3.v7.min.js"></script>
<script>
(function() {{
    const data = {data_json_2};

    const margin = {{top: 40, right: 30, bottom: 80, left: 80}},
          width = 750 - margin.left - margin.right,
          height = 400 - margin.top - margin.bottom;

    const svg = d3.select("#viz2_container")
      .append("svg")
        .attr("width", width + margin.left + margin.right)
        .attr("height", height + margin.top + margin.bottom)
      .append("g")
        .attr("transform", `translate(${{margin.left}},${{margin.top}})`);

    const races = Array.from(new Set(data.map(d => d["Race and ethnicity"])));
    const sexes = ["Men", "Women"];

    const x0 = d3.scaleBand().domain(races).range([0, width]).padding(0.25);
    const x1 = d3.scaleBand().domain(sexes).range([0, x0.bandwidth()]).padding(0.05);

    const maxY = d3.max(data, d => d["Median Earnings (USD)"]);
    const y = d3.scaleLinear().domain([0, maxY * 1.15]).range([height, 0]);

    const color = d3.scaleOrdinal().domain(sexes).range(["#1f77b4", "#e377c2"]);

    svg.append("g")
       .attr("transform", `translate(0,${{height}})`)
       .call(d3.axisBottom(x0))
       .selectAll("text")
         .style("font-size", "11px");

    svg.append("g").call(d3.axisLeft(y).tickFormat(d => "$" + d3.format(",")(d)));

    const barGroups = svg.append("g")
      .selectAll("g")
      .data(races)
      .join("g")
        .attr("transform", d => `translate(${{x0(d)}},0)`);

    barGroups.selectAll("rect")
      .data(r => sexes.map(sex => data.find(item => item["Race and ethnicity"] === r && item["Sex"] === sex)))
      .join("rect")
        .attr("x", d => x1(d["Sex"]))
        .attr("y", d => y(d["Median Earnings (USD)"]))
        .attr("width", x1.bandwidth())
        .attr("height", d => height - y(d["Median Earnings (USD)"]))
        .attr("fill", d => color(d["Sex"]));

    barGroups.selectAll("text")
      .data(r => sexes.map(sex => data.find(item => item["Race and ethnicity"] === r && item["Sex"] === sex)))
      .join("text")
        .attr("x", d => x1(d["Sex"]) + x1.bandwidth() / 2)
        .attr("y", d => y(d["Median Earnings (USD)"]) - 5)
        .attr("text-anchor", "middle")
        .style("font-size", "10px")
        .text(d => "$" + d3.format(",")(d["Median Earnings (USD)"]));

    svg.append("text")
       .attr("x", width / 2)
       .attr("y", -15)
       .attr("text-anchor", "middle")
       .style("font-size", "15px")
       .style("font-weight", "bold")
       .text("Медіанний заробіток за расою/етнічністю та статтю (Загальні показники)");

    const legend = svg.append("g").attr("transform", `translate(${{width - 100}}, 0)`);
    sexes.forEach((sex, i) => {{
        legend.append("rect").attr("x", 0).attr("y", i * 20).attr("width", 12).attr("height", 12).attr("fill", color(sex));
        legend.append("text").attr("x", 18).attr("y", i * 20 + 10).text(sex === "Men" ? "Чоловіки" : "Жінки").style("font-size", "12px");
    }});
}})();
</script>
"""

display(HTML(html_code_2))
with open("serious_viz_2.html", "w", encoding="utf-8") as f:
    f.write(html_code_2)