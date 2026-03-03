import streamlit as st
import pandas as pd

# ---------------------------------------------------
# 🏦 Banking Customer Support AI Agent
# Multi-Agent Architecture:
# 1️⃣ Feedback Handler Agent (Sentiment Analysis)
# 2️⃣ Query Handler Agent (Detect & Check Existing Ticket)
# 3️⃣ Ticket Creator Agent (Create New Ticket)
# ---------------------------------------------------

st.title("🏦 Banking Customer Support AI Agent")
st.write("AI-Powered Multi-Agent System for Banking Query & Feedback Management")

TICKET_FILE = "support_tickets.csv"

# ---------------------------------------------------
# Ensure Ticket Database Exists
# ---------------------------------------------------
try:
    df = pd.read_csv(TICKET_FILE)
except:
    df = pd.DataFrame(columns=["Ticket_ID", "Query", "Status"])
    df.to_csv(TICKET_FILE, index=False)

# ---------------------------------------------------
# 🤖 Agent 1: Feedback Handler Agent
# Performs basic sentiment classification
# ---------------------------------------------------
def analyze_sentiment(text):
    text = text.lower()
    if any(word in text for word in ["bad", "poor", "not happy", "complaint", "worst"]):
        return "Negative"
    elif any(word in text for word in ["good", "great", "excellent", "happy", "satisfied"]):
        return "Positive"
    else:
        return "Neutral"

# ---------------------------------------------------
# 🤖 Agent 2: Query Detection Agent
# Determines whether input is a banking query
# ---------------------------------------------------
def is_query(text):
    query_keywords = [
        "status", "issue", "problem",
        "not working", "application",
        "loan", "card", "transaction"
    ]
    return any(keyword in text.lower() for keyword in query_keywords)

# ---------------------------------------------------
# 🤖 Agent 3: Query Handler Agent
# Checks if ticket already exists
# ---------------------------------------------------
def check_existing_ticket(query):
    df = pd.read_csv(TICKET_FILE)  # Always load latest data
    for index, row in df.iterrows():
        if query.lower() in str(row["Query"]).lower():
            return row["Ticket_ID"], row["Status"]
    return None

# ---------------------------------------------------
# 🤖 Agent 4: Ticket Creator Agent
# Creates a new professional Ticket ID (T1001 format)
# ---------------------------------------------------
def create_new_ticket(query):
    df = pd.read_csv(TICKET_FILE)

    if df.empty:
        new_id = "T1001"
    else:
        last_id = str(df["Ticket_ID"].iloc[-1])

        if last_id.startswith("T"):
            last_number = int(last_id.replace("T", ""))
            new_id = f"T{last_number + 1}"
        else:
            new_id = "T1001"

    new_ticket = pd.DataFrame([{
        "Ticket_ID": new_id,
        "Query": query,
        "Status": "Open"
    }])

    df = pd.concat([df, new_ticket], ignore_index=True)
    df.to_csv(TICKET_FILE, index=False)

    return new_id

# ---------------------------------------------------
# 🖥️ User Interface Section
# ---------------------------------------------------
user_input = st.text_area("Enter your banking query or feedback:")

if st.button("Submit"):

    if user_input.strip() == "":
        st.error("Please enter a valid message.")

    else:
        st.subheader("🤖 Agent Analysis")

        # Step 1: Sentiment Analysis
        sentiment = analyze_sentiment(user_input)
        st.write(f"🧠 Feedback Handler Agent → Sentiment: **{sentiment}**")

        # Step 2: Query Detection
        if is_query(user_input):
            st.write("📌 Query Handler Agent → Banking query detected")

            existing = check_existing_ticket(user_input)

            # Step 3: Check Existing Ticket
            if existing:
                st.success(
                    f"🎫 Existing Ticket Found!\n\nTicket ID: {existing[0]}  \nStatus: {existing[1]}"
                )
            else:
                st.write("🛠️ Ticket Creator Agent → Creating new support ticket...")
                new_ticket_id = create_new_ticket(user_input)
                st.warning(f"✅ New Ticket Created Successfully! Ticket ID: {new_ticket_id}")

        else:
            st.info("💬 Feedback Handler Agent → This is feedback. No ticket created.")

# ---------------------------------------------------
# 📋 Display Ticket Database
# ---------------------------------------------------
st.subheader("📋 Current Support Tickets")

updated_df = pd.read_csv(TICKET_FILE)
st.dataframe(updated_df)
# ---------------------------------------------------
# 🔄 Ticket Status Update Section
# ---------------------------------------------------
st.subheader("🔄 Update Ticket Status")

tickets_df = pd.read_csv(TICKET_FILE)

if not tickets_df.empty:

    selected_ticket = st.selectbox(
        "Select Ticket ID to Update:",
        tickets_df["Ticket_ID"]
    )

    new_status = st.selectbox(
        "Select New Status:",
        ["Open", "In Progress", "Closed"]
    )

    if st.button("Update Status"):
        tickets_df.loc[
            tickets_df["Ticket_ID"] == selected_ticket,
            "Status"
        ] = new_status

        tickets_df.to_csv(TICKET_FILE, index=False)

        st.success(f"Ticket {selected_ticket} updated to '{new_status}' successfully!")
else:
    st.info("No tickets available to update.")
