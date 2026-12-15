import pymupdf,json
d=pymupdf.open('reports/final/Bao_cao.pdf')
for p in d:
    assert chr(65533) not in p.get_text()
    assert all(b[0]>=0 and b[2]<=p.rect.width and b[3]<=p.rect.height for b in p.get_text('blocks'))
assert '46.14' in d[18].get_text() and '77.19' in d[19].get_text()
print(json.dumps(dict(pages=len(d),images=sum(len(p.get_images()) for p in d))))
