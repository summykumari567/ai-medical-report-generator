import os
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv
from rag_engine import RAGEngine
from pdf_generator import generate_pdf

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

rag = RAGEngine()

def generate_report(name, age, gender, symptoms, diagnosis, test_results):

    query = f"{symptoms} {diagnosis} {test_results}"
    context = rag.retrieve(query)

    prompt = f"""
    You are a professional medical report generator.

    Use the following medical guidelines:

    {context}

    Patient Name: {name}
    Age: {age}
    Gender: {gender}
    Symptoms: {symptoms}
    Diagnosis: {diagnosis}
    Test Results: {test_results}

    Generate a structured medical report with:
    - Patient Information
    - Clinical Findings
    - Diagnosis
    - Treatment Plan
    - Recommendations
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You generate professional structured medical reports."},
            {"role": "user", "content": prompt}
        ],
    )

    report_text = response.choices[0].message.content
    pdf_path = generate_pdf(report_text, name)

    return report_text, pdf_path


with gr.Blocks() as demo:
    gr.Markdown("# 🏥 AI Medical Report Generator (Healthcare Ready)")

    name = gr.Textbox(label="Patient Name")
    age = gr.Textbox(label="Age")
    gender = gr.Textbox(label="Gender")
    symptoms = gr.Textbox(label="Symptoms")
    diagnosis = gr.Textbox(label="Diagnosis")
    test_results = gr.Textbox(label="Test Results")

    generate_btn = gr.Button("Generate Report")

    output = gr.Textbox(label="Generated Medical Report", lines=18)
    pdf_file = gr.File(label="Download PDF")

    generate_btn.click(
        generate_report,
        inputs=[name, age, gender, symptoms, diagnosis, test_results],
        outputs=[output, pdf_file]
    )

demo.launch()

