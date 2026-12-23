import os
import shutil
import subprocess

from make_docx import create_report
from chapter1_intro import build_chapter1
from chapter2_lit import build_chapter2
from chapter3_req import build_chapter3
from chapter4_tools import build_chapter4
from chapter5_design import build_chapter5
from chapter6_testing import build_chapter6
from chapter7_snapshots import build_chapter7
from chapter8_concl import build_chapter8

def main():
    print("=== Building VisionCare Final Report DOCX ===")
    doc = create_report()
    
    print("Adding Chapter 1: Introduction...")
    build_chapter1(doc)
    
    print("Adding Chapter 2: Literature Survey...")
    build_chapter2(doc)
    
    print("Adding Chapter 3: System Requirements...")
    build_chapter3(doc)
    
    print("Adding Chapter 4: Development Tools...")
    build_chapter4(doc)
    
    print("Adding Chapter 5: Design and Implementation...")
    build_chapter5(doc)
    
    print("Adding Chapter 6: Testing and Results...")
    build_chapter6(doc)
    
    print("Adding Chapter 7: Snapshots...")
    build_chapter7(doc)
    
    print("Adding Chapter 8, Future Scope, References, Appendices...")
    build_chapter8(doc)
    
    out_docx = r"D:\VisionCare\VisionCare_Final_Report_Editable.docx"
    doc.save(out_docx)
    print(f"Successfully saved DOCX: {out_docx}")
    
    # Copy to Desktop as well
    desktop_docx = r"C:\Users\Admin\Desktop\VisionCare_Final_Report_Editable.docx"
    shutil.copyfile(out_docx, desktop_docx)
    print(f"Copied DOCX to Desktop: {desktop_docx}")

if __name__ == "__main__":
    main()
