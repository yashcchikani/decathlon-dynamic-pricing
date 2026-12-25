# Seasonal Dynamic Pricing Tool (Mountain Department)

A machine learning-assisted pricing simulation and Streamlit web app built to automate seasonal repricing decisions for the Mountain department while enforcing profit margin guardrails[span_0](start_span)[span_0](end_span)[span_1](start_span)[span_1](end_span)[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span)[span_4](start_span)[span_4](end_span).

## Business Context & Problem
Seasonal repricing in the Mountain department previously depended on manual competitor price checks, manual clearance margin calculations, and physical re-tagging[span_5](start_span)[span_5](end_span). That process took **7+ days**, kept floor staff away from customer service, and caused pricing inaccuracies and delayed rollouts[span_6](start_span)[span_6](end_span). Because store-level teams did not have corporate POS API access and Decathlon floor sales data is confidential, this solution was designed as a local workflow with built-in margin protection and validated using a scaled synthetic dataset[span_7](start_span)[span_7](end_span)[span_8](start_span)[span_8](end_span).

## How It Works
- **Inputs:** Competitor pricing, product cost, seasonality, and holiday indicators[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span).
- **Predictive & Optimisation Engine:** Uses a Python **Random Forest** regressor and a 50-candidate price simulation loop to model demand and evaluate projected revenue across candidate prices[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span).
- **Floor Interface & Guardrails:** Delivers recommendations through a lightweight **Streamlit** interface with hardcoded cost guardrails to block below-cost pricing and prevent margin-eroding mistakes[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span)[span_15](start_span)[span_15](end_span).

## Key Impact & Validation
- **Cycle Time:** Saved **7+ days** of manual repricing calculation effort, freeing floor staff for customer service[span_16](start_span)[span_16](end_span)[span_17](start_span)[span_17](end_span).
- **Commercial Lift:** Supported **>14% YoY February turnover growth** (**>20%** on weekends and **>8.5%** on weekdays), alongside lift across department turnover, Average Basket Value (ABV), and basket quantity[span_18](start_span)[span_18](end_span).
- **Adoption & Recognition:** Adopted locally across Mountain section teams as a proof of concept and awarded full marks as a BSc capstone project[span_19](start_span)[span_19](end_span)[span_20](start_span)[span_20](end_span).

## Repository Structure
- `app.py` — Streamlit web application for interactive price simulation and recommendations[span_21](start_span)[span_21](end_span)[span_22](start_span)[span_22](end_span)[span_23](start_span)[span_23](end_span).
- `generate_data.py` — Script for generating the scaled synthetic dataset for safe testing and reproducibility[span_24](start_span)[span_24](end_span)[span_25](start_span)[span_25](end_span).
- `train_model.py` — Script for training the Random Forest pricing model[span_26](start_span)[span_26](end_span)[span_27](start_span)[span_27](end_span).
- `pricing_model.pkl` — Serialised trained pricing model used by the app[span_28](start_span)[span_28](end_span).
- `sales_data.csv` — Synthetic dataset used for model training and simulation[span_29](start_span)[span_29](end_span)[span_30](start_span)[span_30](end_span).
