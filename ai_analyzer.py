
import os
import json
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_quotation(pdf_text):

    prompt = f"""
    Analyze this supplier quotation and extract the following details:

    1. Supplier name
    2. Quotation number
    3. Product name
    4. Product price
    5. Tax
    6. Delivery charges
    7. Discount
    8. Total amount
    9. Warranty
    10. Payment terms

    Rules:
    - If information is missing, write "Not specified".
    - Never guess or invent values.
    - Extract the total amount exactly as mentioned in the quotation.
    - Return only valid JSON.

    Use these exact JSON keys:
    supplier_name, quotation_number, product_name,
    product_price, tax, delivery_charges, discount,
    total_amount, warranty, payment_terms.

    QUOTATION:
    {pdf_text}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        reasoning_effort="low",
        temperature=0,
        max_completion_tokens=2000
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise ValueError("AI returned an empty response.")

    return json.loads(result)
