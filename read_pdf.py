from pypdf import PdfReader
pdf = PdfReader("data/motor_vehicle_act.pdf.pdf")

with open("data/motor_vehicle_act.txt", "w", encoding="utf-8") as output_file:
    for page in pdf.pages:
        text = page.extract_text() or ""
        output_file.write(text + "\n")

print("PDF text saved in data/motor_vehicle_act.txt")