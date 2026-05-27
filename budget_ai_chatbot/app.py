import streamlit as st
from PIL import Image

from database import *
from receipt_ai import *
from analytics import *
from chatbot import *
from jobs import *

# Initialize database
initialize_database()

# Page settings
st.set_page_config(
    page_title="AI Budget Assistant",
    layout="wide"
)

st.title("💰 AI Budget Assistant")

# Sidebar
menu = st.sidebar.selectbox(
    "Select Feature",
    [
        "Add Transaction",
        "Receipt Scanner",
        "Dashboard",
        "AI Advice",
        "AI Chatbot",
        "Student Jobs"
    ]
)

# ---------------------------------------------------
# ADD TRANSACTION
# ---------------------------------------------------

if menu == "Add Transaction":

    st.header("Add Transaction")

    transaction_type = st.selectbox(
        "Type",
        ["Income", "Expense"]
    )

    category = st.text_input("Category")

    amount = st.number_input(
        "Amount",
        min_value=0.0
    )

    description = st.text_input(
        "Description"
    )

    date = st.date_input("Date")

    if st.button("Save"):

        add_transaction(
            transaction_type,
            category,
            amount,
            description,
            str(date)
        )

        st.success(
            "Transaction added!"
        )

# ---------------------------------------------------
# RECEIPT SCANNER
# ---------------------------------------------------

elif menu == "Receipt Scanner":

    st.header("Receipt Scanner")

    uploaded_file = st.file_uploader(
        "Upload Receipt",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        st.image(image)

        text = extract_text(image)

        amount = detect_total(text)

        category = classify_category(text)

        st.subheader("Extracted Text")

        st.text(text)

        st.success(
            f"Amount Detected: RM {amount}"
        )

        st.success(
            f"Category: {category}"
        )

# ---------------------------------------------------
# DASHBOARD
# ---------------------------------------------------

elif menu == "Dashboard":

    st.header("Dashboard")

    dataframe = get_transactions()

    st.dataframe(dataframe)

    summary = calculate_summary(
        dataframe
    )

    st.metric(
        "Income",
        f"RM {summary['income']:.2f}"
    )

    st.metric(
        "Expenses",
        f"RM {summary['expenses']:.2f}"
    )

    st.metric(
        "Balance",
        f"RM {summary['balance']:.2f}"
    )

    figure = create_expense_chart(
        dataframe
    )

    st.plotly_chart(
        figure,
        use_container_width=True
    )

# ---------------------------------------------------
# AI ADVICE
# ---------------------------------------------------

elif menu == "AI Advice":

    st.header("AI Financial Advice")

    dataframe = get_transactions()

    summary = calculate_summary(
        dataframe
    )

    if st.button("Generate Advice"):

        advice = generate_financial_advice(
            summary
        )

        st.write(advice)

# ---------------------------------------------------
# AI CHATBOT
# ---------------------------------------------------

elif menu == "AI Chatbot":

    st.header("Budget Chatbot")

    user_message = st.text_input(
        "Ask anything about budgeting"
    )

    if st.button("Send"):

        response = chatbot_response(
            user_message
        )

        st.write(response)

# ---------------------------------------------------
# STUDENT JOBS
# ---------------------------------------------------

elif menu == "Student Jobs":

    st.header("Nearby Student Jobs")

    location = st.text_input(
        "Location",
        "Petaling Jaya"
    )

    if st.button("Search Jobs"):

        jobs = search_jobs(location)

        for job in jobs:

            st.subheader(job["title"])

            st.write(
                job["company"]["display_name"]
            )

            st.write(
                job["location"]["display_name"]
            )

            st.write(
                job["description"][:250]
            )