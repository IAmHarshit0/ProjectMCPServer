# Portfolio ML MCP Server

A unified **Model Context Protocol (MCP) Server** that exposes multiple Machine Learning models as AI-callable tools. The project demonstrates how traditional ML models can be integrated into modern AI agent ecosystems through MCP.

## Features

### Heart Disease Prediction

Predicts the likelihood of heart disease based on patient health metrics.

**Inputs**

* Age
* Blood Pressure
* Cholesterol
* BMI
* Sleep Hours
* Triglycerides
* Blood Sugar
* CRP
* Homocysteine
* Gender
* Exercise Habits

**Output**

* Risk Probability
* Risk Category
* Model Decision

---

### Sales Forecasting

Forecasts product sales using product and outlet information.

**Inputs**

* Item Weight
* Item Visibility
* Item Type
* Item Fat Content
* Item MRP
* Outlet Size
* Outlet Type
* Outlet Location
* Outlet Identifier
* Outlet Age

**Output**

* Predicted Sales Value

---

### Used Car Price Estimation

Estimates the market value of a used vehicle.

**Inputs**

* Brand
* Fuel Type
* Transmission
* Ownership
* Seller Type
* Year
* Kilometers Driven
* Mileage
* Engine Capacity
* Maximum Power
* Seating Capacity

**Output**

* Estimated Vehicle Price

---

## Architecture

```text
User
  ↓
AI Agent
  ↓
MCP Client
  ↓
Portfolio ML MCP Server
  ├── Heart Disease Prediction
  ├── Sales Forecasting
  └── Used Car Price Estimation

```

The MCP server allows AI agents to access machine learning models through standardized tool calls.

---

## Tech Stack

* Python
* MCP (Model Context Protocol)
* FastMCP
* Scikit-Learn
* NumPy

---

## Project Structure

```text
Portfolio_ML_MCP_Server/

├── mcp_server.py
│
├── Utils/
│   ├── utilHD.py
│   ├── utilSF.py
│   ├── utilOC.py
│   ├── utilMR.py
│   ├── utilHD.py
│   │
│   ├── JSON/
│   │   └── ColumnsHD.json
│   │   └── ColumnsOC.json
│   │
│   └── Pickle/
│       ├── encode.pkl
│       ├── model.pkl
│       ├── Heart_Disease.pickle
│       ├── Old_Car.pickle
│       └── Scaler.pickle
│
└── testmcp.py
```

---

## Running the Server

```bash
python mcp_server.py
```

---

## Tool Discovery Test

```bash
python testmcp.py
```

Example output:

```text
predict_heart_disease_tool
forecast_sales_tool
estimated_price_tool
recommend_movies_tool
recommend_anime_tool
```

---

## Motivation

Most machine learning projects stop at a web interface or notebook demonstration. This project explores a more modern approach by exposing machine learning models as MCP tools that can be discovered and used by AI agents.

The goal is to bridge traditional ML systems with emerging AI agent ecosystems.

---

## Future Improvements

* Agent integration demonstrations
* Model explainability tools
* Financial analytics tools
* AutoML capabilities
* Multi-agent workflows
* Docker support
* Cloud deployment

---

## Disclaimer

The Heart Disease Prediction tool is intended for educational and research purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment.
