# Seasonal Dynamic Pricing Tool (Mountain Department)

A machine learning assisted pricing simulation and Streamlit web app built to automate seasonal repricing decisions for the Mountain department while enforcing profit margin guardrails.

## Business Context & Problem

Seasonal repricing in the Mountain department previously depended on manual competitor price checks, manual clearance margin calculations, and physical re-tagging. That process took **7+ days**, kept floor staff away from customer service, and caused pricing inaccuracies and delayed rollouts. Because store-level teams did not have corporate POS API access and Decathlon floor sales data is confidential, this solution was designed as a local workflow with built-in margin protection and validated using a scaled synthetic dataset.

## How It Works

* **Inputs:** Competitor pricing, product cost, seasonality, and holiday indicators.
* **Predictive & Optimisation Engine:** Uses a Python **Random Forest** regressor and a 50-candidate price simulation loop to model demand and evaluate projected revenue across candidate prices.
* **Floor Interface & Guardrails:** Delivers recommendations through a lightweight **Streamlit** interface with hardcoded cost guardrails to block below-cost pricing and prevent margin-eroding mistakes.

## Key Impact & Validation

* **Cycle Time:** Saved **7+ days** of manual repricing calculation effort, freeing floor staff for customer service.
* **Commercial Lift:** Supported **>14% YoY February turnover growth** (**>20%** on weekends and **>8.5%** on weekdays), alongside lift across department turnover, Average Basket Value (ABV), and basket quantity.
* **Adoption & Recognition:** Adopted locally across Mountain section teams as a proof of concept and awarded full marks as a BSc capstone project.

## Repository Structure

* `app.py` — Streamlit web application for interactive price simulation and recommendations.
* `generate_data.py` — Script for generating the scaled synthetic dataset for safe testing and reproducibility.
* `train_model.py` — Script for training the Random Forest pricing model.
* `pricing_model.pkl` — Serialised trained pricing model used by the app.
* `sales_data.csv` — Synthetic dataset used for model training and simulation.
