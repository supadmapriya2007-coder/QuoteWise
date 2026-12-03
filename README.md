
# QuoteWise – AI-Powered Quotation Comparison Assistant

QuoteWise is an AI-powered application that helps users analyse and compare supplier quotations in PDF format.

It extracts important quotation details using AI, stores the information in a database, and helps users identify the most cost-effective supplier.

## Features

- Upload multiple supplier quotation PDFs
- Extract quotation details automatically
- AI-powered quotation analysis
- Compare supplier prices
- Identify the lowest quotation
- View quotation history
- Download comparison reports in Excel format

## Technologies Used

- Python
- Streamlit
- Groq AI API
- PyMuPDF
- SQLite
- Pandas
- Plotly
- OpenPyXL

## Project Structure

```text
QuoteWise/
│
├── app.py
├── pdf_reader.py
├── ai_analyzer.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── database/
└── uploaded_pdfs/
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd QuoteWise
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

## Run the Application

```bash
streamlit run app.py
```

## Project Purpose

QuoteWise aims to simplify quotation analysis and supplier selection by reducing manual comparison efforts and supporting better purchasing decisions.

## Author

Developed as an AI-based internship project.
