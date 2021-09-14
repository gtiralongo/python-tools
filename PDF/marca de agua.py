import PyPDF2

# from PIL import Image

# image1 = Image.open(r'Instagram-Follow-Button.png')
# im1 = image1.convert('RGB')
# im1.save(r'Follow.pdf')

# anda medio raro
tamplate = PyPDF2.PdfFileReader(open('Instructivo VPN GCBA - COVID-19.pdf.pdf','rb')) # probar este'.\\PDF\\Instructivo VPN GCBA - COVID-19.pdf.pdf'
marca = PyPDF2.PdfFileReader(open('Follow.pdf', 'rb'))
output = PyPDF2.PdfFileWriter()

for p in range(tamplate.getNumPages()):
    hoja = tamplate.getPage(p)
    hoja.mergePage(marca.getDocumentInfo())
    # hoja.mergePage(marca.getPage(0))
    output.addPage(hoja)

with open('marca con info.pdf', 'wb') as file:
    output.write(file)
# PyPDF2.pdf.convertToInt()