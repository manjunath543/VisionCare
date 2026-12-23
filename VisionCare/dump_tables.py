import docx

doc = docx.Document(r"C:\Users\Admin\Desktop\VisionCare_Major_Project_Report (4).docx")
with open("visioncare_docx_tables.txt", "w", encoding="utf-8") as f:
    for idx, table in enumerate(doc.tables):
        f.write(f"=== TABLE {idx+1} ===\n")
        for r_idx, row in enumerate(table.rows):
            row_vals = [cell.text.strip().replace("\n", " ") for cell in row.cells]
            f.write(f"Row {r_idx}: " + " | ".join(row_vals) + "\n")
        f.write("\n")
print("Wrote visioncare_docx_tables.txt, tables:", len(doc.tables))
