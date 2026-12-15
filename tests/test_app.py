from streamlit.testing.v1 import AppTest
import pytest

@pytest.mark.parametrize('page',range(7))
def test_pages(page):
    app=AppTest.from_file('app/main.py',default_timeout=45).run()
    assert not app.exception
    app.sidebar.radio[0].set_value(app.sidebar.radio[0].options[page]).run()
    assert not app.exception
    if page==4:
        app.selectbox[0].set_value('MT_362')
        app.selectbox[1].set_value('S24')
        app.run()
        assert not app.exception and len(app.dataframe[0].value)==24
        assert len(app.get('download_button'))==1

def test_download_csv():
    import io
    import pandas as pd
    from unittest.mock import patch
    import streamlit as st
    with patch.object(st,'download_button',wraps=st.download_button) as download:
        app=AppTest.from_file('app/main.py',default_timeout=40).run()
        app.sidebar.radio[0].set_value('Dự báo 24 giờ').run()
        assert not app.exception
        payload=download.call_args.args[1]
        assert payload.startswith(b'\xef\xbb\xbf')
        df=pd.read_csv(io.BytesIO(payload))
        assert list(df['Giờ'])==list(range(24))
        assert (df['Cận dưới']<=df['Dự báo']).all()
        assert (df['Cận trên']>=df['Dự báo']).all()
        assert df['Ngoài khoảng'].equals(~df['Thực tế'].between(df['Cận dưới'],df['Cận trên']))
