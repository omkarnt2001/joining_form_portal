from flask import Flask, request, render_template, send_file
from docxtpl import DocxTemplate
from weasyprint import HTML
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def form():
    return render_template('joining_form.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.form.to_dict()
    
    doc = DocxTemplate("final_template.docx")
    doc.render(data)
    output_docx = os.path.join(app.config['UPLOAD_FOLDER'], "output.docx")
    doc.save(output_docx)

    # Convert DOCX → HTML → PDF
    html_content = doc.render(data)  # optional: or use template.html
    pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], "output.pdf")
    HTML(string=html_content).write_pdf(pdf_path)

    return send_file(pdf_path, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5044, debug=True)