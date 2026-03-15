
import sys
import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def parse_markdown_table(lines):
    headers = []
    rows = []
    if not lines:
        return headers, rows
    
    # Parse header
    headers = [h.strip() for h in lines[0].strip().split('|') if h.strip()]
    
    # Parse rows (skip separator line 1)
    for line in lines[2:]:
        row = [c.strip() for c in line.strip().split('|') if c.strip]
        # Remove empty strings from split edges if pipe is at start/end
        if line.strip().startswith('|'):
            row = [c.strip() for c in line.strip().split('|')[1:-1]]
        else:
             row = [c.strip() for c in line.strip().split('|')]
        rows.append(row)
        
    return headers, rows

def create_docx(md_file, docx_file):
    doc = Document()
    
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    table_buffer = []
    in_table = False
    
    for line in lines:
        stripped = line.strip()
        
        # Table detection
        if stripped.startswith('|'):
            in_table = True
            table_buffer.append(stripped)
            continue
        else:
            if in_table:
                # Process table
                headers, rows = parse_markdown_table(table_buffer)
                if headers:
                    table = doc.add_table(rows=1, cols=len(headers))
                    table.style = 'Table Grid'
                    hdr_cells = table.rows[0].cells
                    for i, h in enumerate(headers):
                        hdr_cells[i].text = h.replace('**', '')
                    
                    for row in rows:
                        row_cells = table.add_row().cells
                        for i, cell_text in enumerate(row):
                            if i < len(row_cells):
                                row_cells[i].text = cell_text.replace('**', '')
                
                table_buffer = []
                in_table = False
                doc.add_paragraph() # Spacer
        
        # Headers
        if stripped.startswith('# '):
            doc.add_heading(stripped[2:], 0)
        elif stripped.startswith('## '):
            doc.add_heading(stripped[3:], 1)
        elif stripped.startswith('### '):
            doc.add_heading(stripped[4:], 2)
        elif stripped.startswith('#### '):
            doc.add_heading(stripped[5:], 3)
        # Lists
        elif stripped.startswith('- ') or stripped.startswith('* '):
            doc.add_paragraph(stripped[2:], style='List Bullet')
        # Empty lines
        elif not stripped:
            continue
        # Normal text
        else:
             p = doc.add_paragraph()
             # Bold handling (simple)
             parts = re.split(r'(\*\*.*?\*\*)', stripped)
             for part in parts:
                 if part.startswith('**') and part.endswith('**'):
                     run = p.add_run(part[2:-2])
                     run.bold = True
                 else:
                     p.add_run(part)

    # Flush last table if exists
    if in_table and table_buffer:
        headers, rows = parse_markdown_table(table_buffer)
        if headers:
            table = doc.add_table(rows=1, cols=len(headers))
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            for i, h in enumerate(headers):
                hdr_cells[i].text = h.replace('**', '')
            
            for row in rows:
                row_cells = table.add_row().cells
                for i, cell_text in enumerate(row):
                    if i < len(row_cells):
                        row_cells[i].text = cell_text.replace('**', '')

    doc.save(docx_file)
    print(f"Generated {docx_file}")

if __name__ == '__main__':
    create_docx('/home/sujey/.gemini/antigravity/brain/58eb2634-f732-47fa-b230-7027a2bb82e6/additional_tests.md', 'additional_tests.docx')
