import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

# Load the trained model
model = joblib.load('pricing_model.pkl')

st.title("Dynamic Pricing System (By Yash Chikani)")
st.write("Machine Learning based Price Optimization Engine")

# --- Sidebar: Input Market Conditions ---
st.sidebar.header("Market Conditions")
competitor_price = st.sidebar.number_input("Competitor Price (₹)", min_value=10.0, value=100.0)
seasonality = st.sidebar.selectbox("Seasonality", options=[0, 1, 2], format_func=lambda x: ["Low", "Normal", "Peak"][x])
holiday = st.sidebar.selectbox("Is it a Holiday?", options=[0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
cost_price = st.sidebar.number_input("Product Cost (₹)", min_value=10.0, value=60.0, help="Minimum price to break even")

# --- Logic: Optimization Engine ---
if st.button("Analyze & Recommend Price"):
    
    # 1. Create a range of possible prices to test (-50% to +50% of competitor's price)
    price_range = np.linspace(competitor_price * 0.5, competitor_price * 1.5, 50)
    
    # GUARDRAIL: Filter out candidate prices below cost_price and include exact cost floor
    if cost_price > competitor_price * 1.5:
        st.error(f"Guardrail Triggered: Product Cost (₹{cost_price:.2f}) exceeds maximum simulated price range.")
    else:
        valid_prices = sorted(list(set([cost_price] + [p for p in price_range if p >= cost_price])))
        
        predictions = []
        revenues = []
        
        for price in valid_prices:
            input_data = pd.DataFrame([[competitor_price, seasonality, holiday, price]], 
                                      columns=['competitor_price', 'seasonality', 'holiday', 'our_price'])
            
            # Predict demand
            predicted_qty = max(0, model.predict(input_data)[0])
            
            # Optimize for Total Revenue
            revenue = price * predicted_qty
            
            predictions.append(predicted_qty)
            revenues.append(revenue)

        # 2. Find the Optimal Price among valid (non-loss-making) prices
        max_revenue = max(revenues)
        optimal_index = revenues.index(max_revenue)
        optimal_price = valid_prices[optimal_index]
        predicted_demand_at_optimal = predictions[optimal_index]

        # --- Display Results ---
        st.subheader("Recommendation")
        col1, col2, col3 = st.columns(3)
        col1.metric(label="Optimal Price", value=f"₹{optimal_price:.2f}")
        col2.metric(label="Predicted Sales", value=f"{int(predicted_demand_at_optimal)} units")
        col3.metric(label="Projected Revenue", value=f"₹{max_revenue:.2f}")

        # Notify the user if the guardrail actively blocked lower loss-making prices
        if cost_price > competitor_price * 0.5 and optimal_price <= cost_price * 1.05:
            st.warning(f"Cost Guardrail Active: Below-cost prices (under ₹{cost_price:.2f}) blocked to prevent negative margin.")


        # --- Visualization ---
        st.subheader("Price vs. Revenue Analysis")
        
        fig, ax1 = plt.subplots()
        
        # Plot Revenue across valid prices
        ax1.set_xlabel('Price (₹)')
        ax1.set_ylabel('Projected Revenue (₹)', color='green')
        ax1.plot(valid_prices, revenues, color='green', label='Revenue')
        ax1.tick_params(axis='y', labelcolor='green')
        
        # Highlight Optimal Point & Cost Guardrail Floor
        ax1.axvline(optimal_price, color='red', linestyle='--', label='Optimal Price')
        ax1.axvline(cost_price, color='orange', linestyle=':', label='Cost Guardrail (Min Price)')
        ax1.legend()

        st.pyplot(fig)
        
        st.success(f"The system recommends setting the price at **₹{optimal_price:.2f}** to maximize revenue while protecting margin.")
