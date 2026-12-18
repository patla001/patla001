<p align="center">
  <img src="./assets/hero.svg" alt="$ dbt run --select +ezer: role = AI Engineer, school = San Diego State University, location = San Diego, CA" width="800"/>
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

<h3><code>$ select name, stack, what_it_does from projects where featured;</code></h3>

| name | stack | what it does |
| --- | --- | --- |
| [snowflake-pems-traffic-pipeline](https://github.com/patla001/snowflake-pems-traffic-pipeline) | Snowflake · Airflow · dbt · Tableau | Star schema over 133M hourly freeway readings, with SCD2, incremental models and CI (SDSU capstone) |
| [AI-Research-and-Learning-Copilot](https://github.com/patla001/AI-Research-and-Learning-Copilot) | Databricks · Postgres · Claude | Research assistant on Databricks Apps and Lakebase, with checked citations |
| [weather-prediction-mcp-server-brick-agent](https://github.com/patla001/weather-prediction-mcp-server-brick-agent) | Python · Databricks | FastMCP server exposing 9 weather tools, driven by a Databricks agent with a Lakebase dashboard |
| [healthcare-multi-agent-rag-system](https://github.com/patla001/healthcare-multi-agent-rag-system) | Next.js · FastAPI | Healthcare multi-agent system with enhanced RAG and a testing suite |
| [medication-price-chatbot](https://github.com/patla001/medication-price-chatbot) | Python · MCP | Finds the best medication prices across pharmacies with Tavily + MCP |
| [autoML-dashboard](https://github.com/patla001/autoML-dashboard) | Python · Streamlit | Automated ML platform with model selection and AI insights for CSVs |

<h3><code>$ cat contact.yml</code></h3>

<pre>
github:   <a href="https://github.com/patla001">github.com/patla001</a>
linkedin: <a href="https://www.linkedin.com/in/ezer-patlan/">linkedin.com/in/ezer-patlan</a>
location: San Diego, CA
</pre>
