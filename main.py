from docx import Document

# function for jst reading input file

def read_file(filepath):

    with open(filepath, "r") as f:

        return f.read()
    

# function to basic parsing

def input_parse(text):
    data = {}
    for line in text.split("\n"):

        if ":" in line:

            key, value = line.split(":", 1)

            data[key.strip()] = value.strip()
    return data


# function for ordered content

def template1(data):

    formatted = f"""
        LAB RECORD

        Student Name: {data.get('Student Name')}
        Roll Number: {data.get('Roll Number')}
        Department: {data.get('Department')}
        Experiment Title:
        {data.get('Experiment Title')}
        Aim:
        {data.get('Aim')}
        Procedure: 
        {data.get('Procedure')}
        Result:
        {data.get('Result')}
    """

    return formatted

# function to export to docx

def export_docx(text):

    doc =  Document()

    for line in text.split("\n"):

        doc.add_paragraph(line)

    doc.save("output\lab_report.docx")


def main():

    file_content = read_file("sample_input\\sample.txt")
    print(file_content)

    data = input_parse(file_content)
    print(data)

    formatted_text = template1(data)

    print(formatted_text)

    export_docx(formatted_text)
    print("Report Generated")


if __name__ == "__main__":

    main()