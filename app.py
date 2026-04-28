import streamlit as st
import pandas as pd
from agent.agent import run_agent
try:
    import plotly.graph_objects as go
except:
    go = None

st.set_page_config(page_title="Stock AI Agent", layout="wide")
st.title("Stock Insights AI Agent")


def show_result(intent_type, data, df=None):
    """Display results based on type"""
    if intent_type == "price":
        col1, col2, col3 = st.columns(3)
        col1.metric("Current Price", f"₹{data.get('current_price')}")
        col2.metric("Previous Close", f"₹{data.get('previous_close')}")
        col3.metric("Currency", data.get('currency', 'INR'))
    elif intent_type == "history" and df is not None:
        st.dataframe(df, use_container_width=True)
        if go:
            fig = go.Figure(data=[go.Scatter(x=df.index, y=df["Close"], fill='tozeroy')])
            st.plotly_chart(fig, use_container_width=True)
    elif intent_type == "fundamentals":
        col1, col2, col3 = st.columns(3)
        col1.metric("PE Ratio", data.get('PE'))
        col2.metric("EPS", data.get('EPS'))
        col3.metric("Market Cap", data.get('market_cap'))
    elif intent_type == "comparison" and df is not None:
        st.dataframe(df, use_container_width=True)
    elif intent_type == "news":
        for article in data.get("news", []):
            st.write(f"**{article.get('Title')}**")
            st.caption(f"Source: {article.get('Source')}")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("intent"):
            show_result(msg["intent"].get("intent"), msg.get("result"), msg.get("df"))

# Get user input
user_input = st.chat_input("Ask about any stock:")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)
    
    with st.spinner("Processing..."):
        try:
            intent, result = run_agent(user_input)
            stored_df = None
            
            # Create response message
            if intent.get("intent") == "price":
                response = f"Price of {result.get('symbol')}: ₹{result.get('current_price')}"
            elif intent.get("intent") == "history":
                response = f"Historical data for {intent.get('symbol')}:" if isinstance(result, pd.DataFrame) else "No data"
                stored_df = result if isinstance(result, pd.DataFrame) else None
            elif intent.get("intent") == "fundamentals":
                response = f"Fundamentals for {result.get('symbol')}"
            elif intent.get("intent") == "comparison":
                response = "Stock comparison:" if isinstance(result, pd.DataFrame) else "Comparison failed"
                stored_df = result if isinstance(result, pd.DataFrame) else None
            elif intent.get("intent") == "news":
                response = f"Latest news for {result.get('symbol')}" if result.get("news") else "No news found"
            else:
                response = str(result)
            
            # Save message
            msg = {"role": "assistant", "content": response, "intent": intent, "result": result, "df": stored_df}
            st.session_state.messages.append(msg)
            
            with st.chat_message("assistant"):
                st.write(response)
                show_result(intent.get("intent"), result, stored_df)
        
        except Exception as e:
            error_msg = {"role": "assistant", "content": f"Error: {str(e)}"}
            st.session_state.messages.append(error_msg)
            with st.chat_message("assistant"):
                st.error(f"Error: {str(e)}")
