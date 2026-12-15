"""Kiểm tra hiện vật và tính nhất quán, không thay đổi mô hình."""
import sys,json,subprocess,os
from pathlib import Path
from zipfile import ZipFile
from docx import Document
from pptx import Presentation
from scripts.books import verify
from scripts.publish import OUT,r
from fontTools.ttLib import TTFont
import numpy as np
import pandas as pd

def main():
    verify()
    exp=Path('results/experiments')
    books=json.loads((exp/'books.json').read_text())
    assert len(books)==8 and not any(a['missing'] for a in books)
    for file in OUT.glob('*.*x'):
        with ZipFile(file) as pack:assert pack.testzip() is None
    doc=Document(OUT/'Bao_cao.docx')
    assert len(doc.inline_shapes)==22 and len(doc.tables)==10
    assert 'TOC ' in doc._element.xml
    assert all(shape.width<=doc.sections[0].page_width-doc.sections[0].left_margin-doc.sections[0].right_margin for shape in doc.inline_shapes)
    text=' '.join(p.text for p in doc.paragraphs)
    assert f'{r.MAE:.2f}' in text and f'{r.coverage:.2f}' in text
    fonts=Path(os.environ.get('ML11_FONTS','C:/Windows/Fonts'))
    for name in ['times','timesbd']:
        cmap=TTFont(fonts/(name+'.ttf')).getBestCmap()
        assert not set(c for c in text if ord(c) not in cmap and not c.isspace())
    deck=Presentation(OUT/'Thuyet_trinh.pptx')
    assert len(deck.slides)==15
    for slide in deck.slides:
        assert len(slide.notes_slide.notes_text_frame.text)>100
        assert any(s.shape_type==13 for s in slide.shapes)
        for s in slide.shapes:
            assert s.left>=0 and s.top>=0 and s.left+s.width<=deck.slide_width+5 and s.top+s.height<=deck.slide_height+5
    archive=np.load('results/predictions/test.npz')
    demo=pd.read_csv('results/metrics/demo.csv')
    np.testing.assert_allclose(demo.prediction,archive['p_Hist31'][54,361],rtol=1e-6)
    assert len(demo)==24
    summary=dict(slides=len(deck.slides),docx_tables=len(doc.tables),docx_images=len(doc.inline_shapes),books=len(books),code=sum(a['code'] for a in books),tables=sum(a['tables'] for a in books),figures=sum(a['figures'] for a in books),markdown=sum(a['markdown'] for a in books))
    python=Path(sys.prefix).parent.parent/'python.exe'
    try:import pymupdf
    except ImportError:
        if not python.exists():raise
    else:python=Path(sys.executable)
    summary['pdf']=json.loads(subprocess.check_output([str(python),'scripts/verify_pdf.py'],text=True))
    assert summary['pdf']['pages']==26 and summary['pdf']['images']==22
    (exp/'artifacts.json').write_text(json.dumps(summary,indent=2))
    print(summary)
if __name__=='__main__':main()
