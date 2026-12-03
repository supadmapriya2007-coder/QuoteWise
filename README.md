# QuoteWise – AI-Powered Quotation Comparison Assistant

QuoteWise is an AI-powered application designed to simplify supplier quotation analysis and comparison.

It extracts important information from supplier quotation PDFs using AI, stores the extracted details, and helps users compare quotations to make better purchasing decisions.

## Application Preview

![QuoteWise Dashboard](dashboard.png)

## Features

- Upload multiple supplier quotation PDFs
- Automatically extract quotation details
- AI-powered quotation analysis using Groq
- Compare supplier prices
- Identify the lowest quotation
- View quotation history
- Search saved quotations
- Download comparison reports in Excel format
- Store quotation information using SQLite

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Groq API | AI-powered analysis |
| PyMuPDF | PDF text extraction |
| SQLite | Database management |
| Pandas | Data processing |
| Plotly | Data visualization |
| OpenPyXL | Excel report generation |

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
├── dashboard.png
│
├── database/
│
└── uploaded_pdfs/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/supadmapriya2007-coder/QuoteWise.git
```

### 2. Navigate to the Project Folder

```bash
cd QuoteWise
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

## API Configuration

QuoteWise uses the Groq API for AI-powered quotation analysis.

1. Create a `.env` file in the project folder.
2. Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key.

**Note:** Never upload your `.env` file or API key to GitHub.

## Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The application will open in your web browser.

## Working Process

1. Upload supplier quotation PDFs.
2. Extract text from the uploaded documents.
3. Analyse quotation information using AI.
4. Store extracted information in SQLite.
5. Compare supplier quotations.
6. View results and download Excel reports.

## Project Objective

The main objective of QuoteWise is to reduce manual quotation comparison efforts, simplify supplier evaluation, and support efficient purchasing decisions.

## Future Enhancements

- Public web application deployment
- Advanced quotation insights
- More detailed supplier evaluation
- Enhanced document analysis

## Author

Developed as an AI-based internship project.

**GitHub:** https://github.com/supadmapriya2007-coder