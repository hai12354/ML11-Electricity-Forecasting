from pathlib import Path
import json
import numpy as np
import pandas as pd
from PIL import Image
from streamlit.testing.v1 import AppTest
from scripts.audit_v2 import check, AUD

def test_reference_unchanged():
    check()

def test_metric_replay():
    for name in ['groups','test','wilcoxon']:
        original=Path('results/metrics')/(name+'.csv')
        replay=AUD/'replay/metrics'/original.name
        pd.testing.assert_frame_equal(pd.read_csv(original),pd.read_csv(replay))
    d=pd.read_csv(AUD/'replay.csv').set_index('model')
    assert d.loc['Ridge1','zero_pct']>99.9
    assert d.loc['Ridge100','zero_pct']<1

def test_holiday_reconciliation():
    h=pd.read_csv(AUD/'christmas_hours.csv')
    m=pd.read_csv(AUD/'christmas_meters.csv')
    assert len(h)==24 and len(m)==370
    assert np.isclose(m.share.sum(),100)
    actual=pd.read_csv('results/metrics/groups.csv').query("model=='Hist31' and group=='day' and id=='2014-12-25'").iloc[0]
    for col in ['MAE','bias','coverage']:
        assert np.isclose(h[col].mean(),actual[col]) and np.isclose(m[col].mean(),actual[col])
    assert m.customer.iloc[0]=='MT_279'

def test_real_screens():
    folder=Path('reports/ui_preview')
    log=json.loads((folder/'qa.json').read_text(encoding='utf8'))
    assert len(log)==35 and len({(x['page'],x['width']) for x in log})==35
    for row in log:
        assert not any(row[k] for k in ['errors','alerts','overflow','clipped'])
        w,h=row['width'],row['height']
        with Image.open(folder/f"{row['page']:02}_{w}x{h}.png") as im:
            assert im.size==(w,h)
    f=pd.read_csv(folder/'forecast.csv')
    stored=pd.read_csv('results/metrics/demo.csv')
    np.testing.assert_allclose(f['Dự báo'],stored.prediction,rtol=1e-6)
    assert f['Ngoài khoảng'].sum()==12

def test_empty_day_filter():
    from datetime import date
    app=AppTest.from_file('app/main.py',default_timeout=45).run()
    app.sidebar.radio[0].set_value('Phân tích dữ liệu').run()
    app.date_input[0].set_value((date(2014,12,11),date(2014,12,12)))
    app.selectbox[1].set_value('Ngày lễ').run()
    assert not app.exception and any('Không có số đo' in t.value for t in app.info)

def test_error_state():
    from unittest.mock import patch
    import sys
    sys.path.insert(0,str(Path('app').resolve()))
    import ui
    with patch.object(ui,'read',side_effect=FileNotFoundError):
        app=AppTest.from_file('app/main.py',default_timeout=45).run()
        assert not app.exception and len(app.error)>0 and 'Không đọc được' in app.error[0].value

def test_all_notebook_comments():
    import nbformat
    books=list(Path('notebooks').glob('*.ipynb'))
    assert len(books)==8
    for book in books:
        n=nbformat.read(book,4)
        for ix,cell in enumerate(n.cells):
            if cell.cell_type!='code':continue
            assert cell.execution_count is not None
            assert not any(o.output_type=='error' for o in cell.outputs)
            blocks=[o.data for o in cell.outputs if o.get('data')]
            for i,data in enumerate(blocks):
                if 'image/png' in data or 'text/html' in data:
                    comment=blocks[i+1].get('text/markdown','')
                    assert all(k in comment for k in ['Quan sát','Phân tích','Giải thích','Ý nghĩa nghiệp vụ','Quyết định','Hạn chế']),(book,ix,i)
