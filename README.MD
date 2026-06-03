# Project MCP Server

## Why I Built This

Most of my earlier machine learning projects followed a pretty standard structure:

```text
User
 ↓
Streamlit App
 ↓
Machine Learning Model
```

The problem is that modern AI systems don't interact with software the same way humans do.

An AI agent can't click buttons on a dashboard or fill out a form the way a person can. Instead, it needs tools it can discover and call programmatically.

I wanted to see what it would actually take to convert some of my existing machine learning projects into AI-accessible tools using the Model Context Protocol (MCP).

Instead of building new models, I focused on re-engineering existing projects so they could be used by AI agents.

This repository documents that process.

---

## What Was Converted

Three previously completed machine learning projects were converted into MCP tools:

### Heart Disease Prediction

Originally built as a Streamlit application for estimating heart disease risk based on patient health metrics.

The MCP version exposes the prediction logic as a structured tool that can be called directly by an AI agent.

### Sales Forecasting

Originally designed as a dashboard-based forecasting system.

The MCP version converts the forecasting pipeline into a callable tool that accepts product and outlet features and returns a sales prediction.

### Used Car Price Estimation

Originally built as a web application for estimating second-hand vehicle prices.

The MCP version exposes the trained model through a standardized MCP interface.

---

## What I Actually Learned

The interesting part of this project wasn't machine learning.

The models already existed.

The interesting part was figuring out how to make them usable inside an agent workflow.

Some of the problems I ran into:

### Separating Model Logic from UI Logic

The original projects were tightly coupled to Streamlit.

MCP tools need clean Python functions with structured inputs and outputs.

That meant extracting the prediction logic and removing all UI dependencies.

---

### Jupyter and MCP Do Not Get Along

My first instinct was to test everything from a notebook.

That turned out to be a mistake.

MCP stdio communication relies on subprocesses and standard input/output streams, which behave differently inside Jupyter.

The result was a series of errors that looked completely unrelated to the actual server.

The solution was simply to move MCP testing into standalone Python scripts.

---

### Heavy Startup Logic Can Break MCP

One of the original tools loaded large recommendation-system artifacts during import.

The MCP client would connect, wait for initialization, and then time out before the server finished loading.

The fix was to redesign the loading process and defer expensive operations until they were actually needed.

Although the recommendation system was eventually removed from this repository, debugging that issue taught me a lot about MCP initialization and startup performance.

---

### Tool Discovery is Different from Tool Usage

One thing I learned while working on this project is that there are multiple stages of MCP validation.

First:

```text
Can the server start?
```

Then:

```text
Can a client discover the tools?
```

Then:

```text
Can an AI agent decide to use those tools?
```

This repository currently validates the first two stages.

---

## Current Architecture

```text
User
  ↓
AI Agent
  ↓
MCP Client
  ↓
Project MCP Server
      │
      ├── Heart Disease Prediction
      ├── Sales Forecasting
      └── Used Car Price Estimation
```

The goal is to make traditional machine learning systems available through a standard protocol rather than through a dashboard.

---

## Project Structure

```text
ProjectMCPServer/

├── mcp_server.py
│
├── Utils/
│   ├── utilHD.py
│   ├── utilSF.py
│   └── utilOC.py
│
├── JSON/
│   ├── ColumnsHD.json
│   └── ColumnsOC.json
│
├── Pickle/
│   ├── Heart_Disease.pickle
│   ├── Old_Car.pickle
│   ├── Scaler.pickle
│   ├── model.pkl
│   └── encode.pkl
│
└── testmcp.py
```

---

## Verifying Tool Discovery

The MCP server can be tested locally using:

```bash
python testmcp.py
```

Example output:

```text
Tool(
    name='predict_heart_disease_tool',
    description='Predict the likelihood of heart disease based on patient features.',
    ...
)

Tool(
    name='forecast_sales_tool',
    description='Predict sales for a product.',
    ...
)

Tool(
    name='estimated_price_tool',
    description='Predict the value of a used vehicle.',
    ...
)
```

This confirms that MCP clients can successfully discover the available tools and interpret their schemas.

---

## Future Work

There are a few directions I would like to explore next:

- End-to-end testing with agent frameworks
- Local LLM integration using Ollama
- Dockerized deployment
- Cloud-hosted MCP servers
- Additional ML tools and workflows

---

## Final Thoughts

This project started as an experiment.

The original goal was simply to understand how MCP worked.

By the end, I had converted multiple machine learning projects into discoverable AI tools and gained a much better understanding of how agent systems interact with external capabilities.

For me, the most valuable part wasn't the final server.

It was learning where traditional ML applications break down when you try to place them inside an AI-agent workflow and figuring out how to bridge that gap.
