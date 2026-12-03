
import streamlit as st
import pandas as pd
import plotly.express as px
import os
from io import BytesIO
from dotenv import load_dotenv

# Load environment variables before importing AI module
load_dotenv()

from pdf_reader import extract_text
from ai_analyzer import analyze_quotation
from database import create_table, save_quotation, get_quotations


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="QuoteWise | Smart Procurement",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

os.makedirs("database", exist_ok=True)
create_table()


# ==========================================
# CUSTOM CSS - FONT VISIBILITY
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101010;
    color: #F1EDE5;
}

/* Main page text */
.stMarkdown p,
.stMarkdown li,
[data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"] p {
    color: #EAE6DD !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #F5F0E5 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #171717;
}

section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stRadio label,
section[data-testid="stSidebar"] .stRadio label p {
    color: #EAE6DD !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #E2B85F !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #191919;
    border: 1px solid #765D2E;
    padding: 18px;
    border-radius: 12px;
}

/* Metric labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #E6DCCB !important;
}

/* Metric values */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #E2B85F !important;
}

/* Widget labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label,
[data-testid="stWidgetLabel"] {
    color: #E2B85F !important;
}

/* Text input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #191919 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #B18B43 !important;
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #C8C0B4 !important;
    -webkit-text-fill-color: #C8C0B4 !important;
    opacity: 1 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: #191919 !important;
    color: #FFFFFF !important;
}

/* General buttons */
.stButton button {
    background-color: #E2B85F !important;
    color: #17130B !important;
    border: 1px solid #E2B85F !important;
    border-radius: 8px;
    font-weight: 600 !important;
}

.stButton button:hover {
    background-color: #F0CB7A !important;
    border-color: #F0CB7A !important;
}

/* UPLOAD BUTTON - BLACK TEXT */
[data-testid="stFileUploader"] button,
[data-testid="stFileUploader"] button span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* DOWNLOAD BUTTON - BLACK TEXT */
[data-testid="stDownloadButton"] button,
[data-testid="stDownloadButton"] button span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Captions */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #CFC5B6 !important;
}

/* Dataframe border */
[data-testid="stDataFrame"] {
    border: 1px solid #B18B43 !important;
    border-radius: 10px !important;
}

/* Divider */
hr {
    border-color: #51432A !important;
}

/* Expander */
[data-testid="stExpander"] {
    border: 1px solid #765D2E !important;
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_records():

    records = get_quotations()

    columns = [
        "ID",
        "Supplier",
        "Quotation Number",
        "Product",
        "Product Price",
        "Tax",
        "Delivery Charges",
        "Discount",
        "Total Amount",
        "Warranty",
        "Payment Terms"
    ]

    return pd.DataFrame(records, columns=columns)


def convert_amount(value):

    """Extract a numeric amount from quotation text."""

    try:

        if value is None:
            return None

        text = str(value).replace(",", "")

        import re

        numbers = re.findall(r"-?\d+(?:\.\d+)?", text)

        if numbers:
            return float(numbers[0])

        return None

    except (ValueError, TypeError):

        return None


def make_excel(dataframe):

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        dataframe.to_excel(
            writer,
            index=False,
            sheet_name="Quotation Report"
        )

    return output.getvalue()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <h1 style="color:#E2B85F; font-size:30px;">
        ◈ QuoteWise
    </h1>

    <p style="color:#D6CBB8;">
        AI-Powered Quotation Intelligence
    </p>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Compare Quotations",
            "Quotation History"
        ]
    )

    st.markdown("---")

    st.markdown("""
    <p style="color:#C5BBAA; font-size:13px;">
        QuoteWise Version 1.0<br>
        Powered by Groq AI
    </p>
    """, unsafe_allow_html=True)


# ==========================================
# LOAD DATABASE RECORDS
# ==========================================

df = get_records()


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown("""
    <h1 style="color:#E2B85F;">
        Smarter Decisions. Better Procurement.
    </h1>

    <p style="color:#D6CBB8; font-size:17px;">
        Analyze supplier quotations and make smarter purchasing decisions
        with AI-powered intelligence.
    </p>
    """, unsafe_allow_html=True)

    st.markdown("---")

    total_quotes = len(df)

    if total_quotes > 0:

        suppliers = df["Supplier"].nunique()
        products = df["Product"].nunique()

    else:

        suppliers = 0
        products = 0

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            label="Total Quotations",
            value=total_quotes
        )

    with col2:

        st.metric(
            label="Suppliers",
            value=suppliers
        )

    with col3:

        st.metric(
            label="Products",
            value=products
        )

    st.markdown("---")

    st.subheader("Recent Quotations")

    if not df.empty:

        st.dataframe(
            df.drop(columns=["ID"]),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No quotations available yet. "
            "Upload quotation PDFs from the Compare Quotations page."
        )

    st.markdown("---")

    st.subheader("Get Started")

    st.write(
        "Upload supplier quotation PDFs and let QuoteWise "
        "extract, analyze and compare important details."
    )


# ==========================================
# COMPARE QUOTATIONS
# ==========================================

elif page == "Compare Quotations":

    st.title("Quotation Analysis")

    st.markdown(
        "Upload multiple supplier quotation PDFs for AI-powered analysis."
    )

    uploaded_files = st.file_uploader(
        "Upload quotation PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        st.write(
            f"**{len(uploaded_files)} PDF file(s) selected.**"
        )

    if st.button("Analyze Quotations", use_container_width=True):

        if not uploaded_files:

            st.warning("Please upload at least one PDF file.")

        else:

            progress = st.progress(0)

            successful = 0

            for index, pdf_file in enumerate(uploaded_files):

                try:

                    with st.spinner(
                        f"Analyzing {pdf_file.name}..."
                    ):

                        pdf_text = extract_text(pdf_file)

                        if not pdf_text.strip():

                            st.error(
                                f"No readable text found in {pdf_file.name}."
                            )

                            continue

                        result = analyze_quotation(pdf_text)

                        saved = save_quotation(result)

                        if saved is False:

                            st.info(
                                f"{pdf_file.name}: This quotation "
                                "already exists in the database."
                            )

                        else:

                            successful += 1

                            st.success(
                                f"{pdf_file.name} analyzed successfully!"
                            )

                        with st.expander(
                            f"View analysis: {pdf_file.name}"
                        ):

                            st.json(result)

                except Exception as error:

                    st.error(
                        f"Error processing {pdf_file.name}: {error}"
                    )

                progress.progress(
                    (index + 1) / len(uploaded_files)
                )

            st.success(
                f"Analysis completed. New quotations saved: {successful}"
            )

            st.rerun()

    st.markdown("---")

    st.subheader("Quotation Comparison")

    df = get_records()

    if len(df) >= 2:

        comparison_df = df.copy()

        comparison_df["Numeric Total"] = (
            comparison_df["Total Amount"].apply(convert_amount)
        )

        valid_df = comparison_df.dropna(
            subset=["Numeric Total"]
        )

        if not valid_df.empty:

            chart = px.bar(
                valid_df,
                x="Supplier",
                y="Numeric Total",
                color="Supplier",
                text="Numeric Total",
                title="Supplier Quotation Amount Comparison",
                labels={
                    "Numeric Total": "Quotation Amount",
                    "Supplier": "Supplier"
                }
            )

            # ==================================
            # PLOTLY CHART FONT VISIBILITY FIX
            # ==================================

            chart.update_layout(

                template="plotly_dark",

                plot_bgcolor="#191919",
                paper_bgcolor="#101010",

                font=dict(
                    family="Arial",
                    size=14,
                    color="#F5F0E5"
                ),

                title=dict(
                    font=dict(
                        size=20,
                        color="#E2B85F"
                    )
                ),

                xaxis=dict(
                    title=dict(
                        text="Supplier",
                        font=dict(
                            size=15,
                            color="#E2B85F"
                        )
                    ),

                    tickfont=dict(
                        size=13,
                        color="#FFFFFF"
                    ),

                    showgrid=False,
                    zeroline=False,
                    automargin=True
                ),

                yaxis=dict(
                    title=dict(
                        text="Quotation Amount",
                        font=dict(
                            size=15,
                            color="#E2B85F"
                        )
                    ),

                    tickfont=dict(
                        size=13,
                        color="#FFFFFF"
                    ),

                    gridcolor="#393939",
                    zeroline=False,
                    automargin=True
                ),

                showlegend=False,

                margin=dict(
                    l=90,
                    r=40,
                    t=70,
                    b=90
                )
            )

            chart.update_traces(

                texttemplate="₹%{text:,.2f}",

                textposition="outside",

                textfont=dict(
                    color="#FFFFFF",
                    size=13
                ),

                cliponaxis=False
            )

            st.plotly_chart(
                chart,
                use_container_width=True
            )

            st.subheader("Comparison Details")

            st.dataframe(
                valid_df[
                    [
                        "Supplier",
                        "Product",
                        "Total Amount",
                        "Warranty",
                        "Payment Terms"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            lowest = valid_df.loc[
                valid_df["Numeric Total"].idxmin()
            ]

            st.success(
                f"Lowest quoted amount: {lowest['Supplier']} "
                f"— ₹{lowest['Numeric Total']:,.2f}"
            )

        else:

            st.warning(
                "Could not identify numeric quotation amounts "
                "for comparison."
            )

    else:

        st.info(
            "Upload at least two quotations to compare supplier prices."
        )


# ==========================================
# QUOTATION HISTORY
# ==========================================

elif page == "Quotation History":

    st.title("Quotation History")

    st.write(
        "View and search previously analyzed supplier quotations."
    )

    df = get_records()

    if not df.empty:

        search = st.text_input(
            "Search quotations",
            placeholder="Search supplier, product or quotation number..."
        )

        if search:

            mask = (
                df.astype(str)
                .apply(
                    lambda column: column.str.contains(
                        search,
                        case=False,
                        na=False
                    )
                )
                .any(axis=1)
            )

            filtered_df = df[mask]

        else:

            filtered_df = df

        st.write(
            f"**{len(filtered_df)} quotation(s) found.**"
        )

        st.dataframe(
            filtered_df.drop(columns=["ID"]),
            use_container_width=True,
            hide_index=True
        )

        excel_file = make_excel(
            filtered_df.drop(columns=["ID"])
        )

        st.download_button(
            label="Download Excel Report",
            data=excel_file,
            file_name="QuoteWise_Quotation_History.xlsx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            )
        )

    else:

        st.info(
            "No quotation history available. "
            "Analyze some PDFs to see your records here."
        )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#BDB5A8; padding:10px;">
    QuoteWise | AI-Powered Quotation Comparison Assistant
</div>
""", unsafe_allow_html=True)
