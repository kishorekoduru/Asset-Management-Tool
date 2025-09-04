from bs4 import BeautifulSoup
import sys

column = ['Computer Name','esd','User','Branch','block','port','Operating System', 'System Model', 'Processor', 'Main Circuit Board', 'Drives', 'Memory Modules', 'Display']

data = dict()
for col in column:
    data[col]=[]
def process_html_file(html_file):
    print(html_file.filename)
    file_name=html_file.filename.split('_')[1:]
    file_col=column[1:6]
    # print(len(file_name),len(file_col))
    for i in range(5):
        data[file_col[i]].append(file_name[i])
    content = html_file.read().decode('utf-8')
    soup = BeautifulSoup(content, 'html.parser')
    
    mydiv = soup.find_all('div', class_="rsLeft")
    mydiv += soup.find_all('div', class_="rsRight")
    
    comp_div = soup.find('table', class_="reportHeader").findAll("tr")[1]
    content = comp_div.find('th').next.strip()[:-1]
    value = comp_div.find('td').next.strip()
    data[content].append(value)
    
    for mydi in mydiv:
        content = mydi.find('table').find('caption').next.strip()
        value = mydi.find('table').find('tr').find('td').next.strip()
        if content in column:
            data[content].append(value)
    
   
def uploadedFiles(files):
    for col in column:
        data[col]=[]
    for file in files:
        process_html_file(file)
    return data

