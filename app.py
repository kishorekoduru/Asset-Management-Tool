from flask import Flask, request, send_file,render_template
import os
from process_html import uploadedFiles
import pandas as pd
import io

app = Flask(__name__)

@app.route('/')
def main(): 
    return render_template("index.html") 
    

@app.route('/download',methods=['POST'])
def download_file():
    if request.method=='POST':
        files=request.files.to_dict(flat=False)['file']
    uploaded_files=[]
    for file in files:
        uploaded_files.append(file)
    data=uploadedFiles(uploaded_files)

    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')
    output.seek(0)
    return send_file(output, download_name="Symbiosys.xlsx", as_attachment=True, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    

if __name__ == '__main__': 
    app.run(debug=True)