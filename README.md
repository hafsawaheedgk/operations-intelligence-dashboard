# Operations Intelligence Dashboard

An independent academic-style case study exploring how interactive analytics and rule-based automation can help an operations manager identify departure delays.

**[Open the dashboard](https://hafsawaheedgk.github.io/operations-intelligence-dashboard/)** (available after GitHub Pages is enabled)

## Features
- Interactive 14-day and 7-day reporting views
- Shipment count, on-time departure rate, average delay, and freight volume
- Clickable daily bars with shipment and delay details
- Configurable delay alerts (10, 12, or 15 minutes)
- Statistical screening for unusually high daily average delays
- Plain-language, rules-based summaries for a fictional customer

## Tools
- HTML, CSS, and JavaScript for the interactive dashboard
- Python standard library for the companion CSV analysis script

## How to view
Open `index.html` in any modern browser. No installation or internet connection is required.

To run the separate Python analysis, run `python analyze.py` from this folder.

## Data and scope
The dataset contains **280 synthetic shipment records across 14 numbered reporting days**. It is independently generated for this demonstration and does not contain FedEx, customer, or university-provided operational records. On-time means a departure delay of **15 minutes or less**. This is a prototype, not a production deployment. The anomaly screen is statistical, not a trained AI model, and flagged days are not proof of root causes.

## Business value
The dashboard helps a fictional manager focus on exceptions, compare reporting periods, and communicate findings without manually inspecting every row. A real deployment would require approved operational data, requirements gathering, validation, security controls, and user testing.

## Author
Hafsa Waheed
