<p align="center">
  <img src="./assets/hero.svg" alt="$ dbt run --select +ezer: role = Data & AI Engineer, school = San Diego State University, location = San Diego, CA" width="800"/>
</p>

<h3><code>$ dbt ls --resource-type model --select tag:stack</code></h3>

```text
NAME            LAYER          TOOLS
languages       core           Python · TypeScript · SQL · Swift · Kotlin · C#
ai              agents         RAG · multi-agent systems · MCP (FastMCP) · AWS Bedrock
data            warehouse      Databricks (Lakebase, Vector Search) · Snowflake · dbt · Airflow
web             frontend       Next.js · React · Angular · FastAPI · Streamlit · Three.js
mobile          apps           SwiftUI · Apple Vision · Android (Kotlin)
```

<h3><code>$ select name, stack, status from projects order by pushed_at desc;</code></h3>

| name | stack | what it does |
| --- | --- | --- |
| [weather-prediction-mcp-server-brick-agent](https://github.com/patla001/weather-prediction-mcp-server-brick-agent) | Python · Databricks | FastMCP server exposing 9 weather tools, driven by a Databricks agent with a Lakebase dashboard |
| [snowflake-pems-traffic-pipeline](https://github.com/patla001/snowflake-pems-traffic-pipeline) | Snowflake · Airflow · Tableau | Caltrans PeMS freeway delay analytics (SDSU capstone) |
| [healthcare-multi-agent-rag-system](https://github.com/patla001/healthcare-multi-agent-rag-system) | Next.js · FastAPI | Healthcare multi-agent system with enhanced RAG and a testing suite |
| [medication-price-chatbot](https://github.com/patla001/medication-price-chatbot) | Python · MCP | Finds the best medication prices across pharmacies with Tavily + MCP |
| [autoML-dashboard](https://github.com/patla001/autoML-dashboard) | Python · Streamlit | Automated ML platform with model selection and AI insights for CSVs |
| [growzi-app](https://github.com/patla001/growzi-app) | Swift · Vision | AI photo management using Apple's Vision framework |

<h3><code>$ cat contact.yml</code></h3>

<pre>
github:   <a href="https://github.com/patla001">github.com/patla001</a>
linkedin: <a href="https://www.linkedin.com/in/ezer-patlan/">linkedin.com/in/ezer-patlan</a>
location: San Diego, CA
</pre>
