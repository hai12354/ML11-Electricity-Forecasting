"""Tạo sổ thực hành và chạy từng sổ trong tiến trình kernel mới."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient
import json,sys
from scripts.teaching import TOPICS,first_book

N=Path('notebooks')
def execute(n,path):
    print('Kernel ml11',path,flush=True)
    NotebookClient(n,kernel_name='ml11',timeout=360,resources={'metadata':{'path':str(Path.cwd())}}).execute()
    nb.write(n,path)

def make(reuse_first=False):
    from scripts.lessons import lessons
    chapters=lessons()
    path=N/'01_data_overview.ipynb'
    n=nb.read(path,4)
    if reuse_first:
        cached=nb.read('outputs/overview.ipynb',4)
        assert [c.source for c in cached.cells]==[c.source for c in n.cells]
        n=cached
    n=first_book(n)
    if not n.cells[-1].source.startswith('## Vấn đáp'):
        n.cells.append(nb.v4.new_markdown_cell('## Vấn đáp và kết luận\nVì sao số 0 đầu chuỗi không đủ để suy ra ngày ký hợp đồng? Vì sao không cộng bốn số kW? Hãy dùng kết quả kiểm tra trên để bảo vệ quy ước tổng hợp trong sổ 02.'))
    if reuse_first:nb.write(n,path)
    else:execute(n,path)
    batches=[('02_eda_preprocessing',[1,4,5,6,7]),('03_features_clusters',[8,9,10]),('04_baselines_ml',[2,3,11]),('05_deep_learning',[12]),('06_walk_ablation',[13,14,15]),('07_interval_evaluation',[16,17,18]),('08_errors_conclusion',[19,20,21])]
    for filename,indices in batches:
        cells=[]
        md=lambda s:cells.append(nb.v4.new_markdown_cell(s))
        code=lambda s:cells.append(nb.v4.new_code_cell(s))
        md('# ML11 · '+chapters[indices[0]-1]['title']+'\n\n**Mục tiêu.** '+ ' '.join(chapters[j-1]['question'] for j in indices)+'\n\nTái tạo phân tích từ số liệu đã khóa. Đọc nhãn tiếng Việt của các trường ở ô tiếp theo.')
        number=int(filename[:2])
        title,prior,math,conclusion=TOPICS[number]
        md(f'## Kiến thức cần biết\n{prior}\n\n**Ký hiệu và tính tay.** {math}\n\n**Cách đọc mã.** Hàm lessons đọc các bảng CSV và bản khóa để tạo danh sách bài học. Mỗi mục có bảng, đơn vị và chỉ tiêu so sánh. Sổ kiểm tra kết quả đã có, không học lại.')
        if number in [3,4,5]:
            sections=Path('docs/06_THUAT_TOAN.md').read_text(encoding='utf8').split('\n## ')
            md('## '+sections[number-2])
        code("""# Tìm thư mục gốc dù mở từ VS Code hay Jupyter.
from pathlib import Path
import os, sys
if Path.cwd().name == 'notebooks':
    os.chdir('..')
sys.path.insert(0,str(Path.cwd()))
sys.path.append(str(Path('.packages').resolve()))
from IPython.display import display, Markdown, Image
from scripts.lessons import lessons, insight, figure, F
from scripts.teaching import explain
items = lessons()
def note(s):
    display(Markdown(s))""")
        md('**Từ khóa.** mean (trung bình), median (trung vị), std (độ lệch chuẩn), count và meters (số điểm), train (huấn luyện), validation (xác thực), seconds (giây), coverage (độ bao phủ), width (độ rộng), bias (sai lệch), wins (số lần thắng), cluster (cụm), epoch (vòng học). MAE là sai số tuyệt đối trung bình, RMSE là căn sai số bình phương trung bình, MASE là sai số tuyệt đối chuẩn hóa, WAPE là sai số phần trăm tuyệt đối có trọng số. SSE là tổng bình phương sai lệch, DB và CH là các chỉ số Davies–Bouldin và Calinski–Harabasz.')
        for j in indices:
            a=chapters[j-1]
            md(f"## {a['title']}\n\n**Câu hỏi nghiệp vụ.** {a['question']}\n\n{a['theory']}\n\n**Công thức.** {a['formula']}\n\n**Ví dụ.** {a['example']}")
            md(f"**Đọc bảng.** Tách trường table (bảng số) của mục {j}. Hàm round chỉ làm tròn khi hiển thị. Dùng cột {a['metric']} ({a['unit']}) để tìm cực trị trên số gốc rồi đối chiếu với hình tiếp theo.")
            code(f"""# So sánh các đối tượng trên cùng đơn vị.
item = items[{j-1}]
table = item['table']
display(table.round(5))
note(explain(item,{j}))""")
            md(f"**Đọc hình.** Hàm figure nhận bảng trên, vẽ {a['title'].lower()} rồi lưu hình {j:02}. Kiểm tra đơn vị trục dọc trước khi so sánh.")
            code(f"""# Dựng lại hình từ bảng rồi định lượng khoảng cách.
figure({j},item)
display(Image(filename=str(F/'{j:02}.png'),width=810))
note(explain(item,{j},plot=True))""")
            md('**Hạn chế.** '+a['limit']+'\n\n**Kết luận và ứng dụng.** '+a['action'])
        from scripts.practice import PRACTICE
        md('## Thực hành đối chiếu trên dữ liệu gốc hoặc bản lưu')
        md({2:'Đọc bốn hàng đầu và dùng aggregate (gộp giờ) để so kết quả với Parquet.',3:'Đọc điểm số theo K và xem hình PCA. So K tối ưu với K nhỏ nhất để kiểm tra độ nhạy.',4:'Đọc mảng xác thực, trừ số đo rồi lấy trung bình trị tuyệt đối để đối chiếu lựa chọn.',5:'Đọc mô hình tin cậy trong dự án, đếm trọng số và độ lệch để kiểm tra đầu ra.',6:'So sánh ngày cuối học với ngày đầu đánh giá, sau đó tìm cửa sổ khó nhất.',7:'So sánh từng số đo với cả hai cận, tính cả trường hợp chạm biên để kiểm tra tỷ lệ.',8:'Đọc ví dụ MT_362, tìm giờ có sai số tuyệt đối lớn nhất rồi phân biệt hướng sai.'}[number])
        code(PRACTICE[number])
        md('## Kết luận và hướng cải thiện\n'+conclusion)
        md('## Câu hỏi vấn đáp\n'+'\n'.join('- '+chapters[j-1]['question'] for j in indices)+'\n- Nếu thay đổi thời điểm phát hành, phần nào trong tính toán cần kiểm tra lại?')
        n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'ml11','display_name':'Python (ML11)','language':'python'}})
        execute(n,N/(filename+'.ipynb'))
    verify()

def verify():
    results=[]
    for f in sorted(N.glob('*.ipynb')):
        n=nb.read(f,4)
        nb.validate(n)
        code=[c for c in n.cells if c.cell_type=='code']
        assert all(c.execution_count is not None for c in code)
        tables=figs=comments=0
        missed=[]
        for i,c in enumerate(code):
            out=c.outputs
            for j,o in enumerate(out):
                assert o.output_type!='error'
                data=o.get('data',{})
                tables+=int('text/html' in data)
                figs+=int('image/png' in data)
                comments+=int('text/markdown' in data)
                if 'text/html' in data or 'image/png' in data:
                    after=next((z.get('data',{}) for z in out[j+1:] if z.get('data')), {})
                    if not all(k in after.get('text/markdown','') for k in ['Quan sát','Phân tích','Giải thích','Ý nghĩa nghiệp vụ','Quyết định','Hạn chế']):missed.append([i,j])
        results.append(dict(file=f.name,code=len(code),tables=tables,figures=figs,markdown=comments,missing=missed))
    Path('results/experiments/books.json').write_text(json.dumps(results,indent=2))
    print(results)
if __name__=='__main__':make('--reuse-first' in sys.argv)
