import re
from docx import Document

def read_doc_lines(path):
    doc = Document(path)
    for paragraph in doc.paragraphs:
        for line in paragraph.text.splitlines():
            line = line.strip()
            if line:
                yield line

for line in read_doc_lines('/Users/akshatkumar/Downloads/college assignments /Vitamin D.docx'): # add the file path accordingly
    print(line)

print('\n')
def read_doc_sentences(path):
    doc = Document(path)
    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        if text:
            for sentence in re.split(r'(?<=[.!?])\s+', text):
                if sentence:
                    yield sentence
                    print('\n')

for line in read_doc_sentences('/Users/akshatkumar/Downloads/college assignments /Vitamin D.docx'): # add the file path accordingly
    print(line)
print('\n')
sentence = read_doc_sentences('/Users/akshatkumar/Downloads/college assignments /Vitamin D.docx')
print(next(sentence))
print(next(sentence))
print(next(sentence))
print('\n')

print('first loop')
gen = read_doc_sentences('/Users/akshatkumar/Downloads/college assignments /Vitamin D.docx')
for pice in gen:
    print(pice)

print('second loop')
for pice in gen:
    print(pice)


