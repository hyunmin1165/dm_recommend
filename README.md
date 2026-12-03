# Online Retail 상품 추천

UCI Online Retail의 주문 기록을 바탕으로 고객별 상품을 추천한다. 화면에서 구매 이력과 함께 처음 사볼 만한 상품 10개, 다음 주문에 담길 만한 상품 10개를 볼 수 있다.

## 실행 환경

- Python 3.12
- VS Code의 Python, Jupyter 확장

프로젝트 폴더에서 가상 환경을 만들고 필요한 패키지를 설치한다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 실행 방법

1. 원본 Excel 파일을 `data/raw/Online Retail.xlsx`에 둔다. [UCI Online Retail 데이터 (CC BY 4.0)](https://archive.ics.uci.edu/dataset/352/online+retail)
2. VS Code에서 프로젝트 폴더를 열고 `Online_Retail_Recommender.ipynb`를 연다. `.venv`의 Python을 커널로 선택하고 **모두 실행**을 누른다.
3. 노트북 실행이 끝나면 아래 명령으로 추천 화면을 열고 고객 ID를 선택한다.

```powershell
.\.venv\Scripts\python.exe gui.py
```

## 디렉터리

- `data/raw/`에 원본 Excel 파일을 둔다.
- `data/processed/`에는 노트북이 만든 원본 캐시와 전처리 데이터가 저장된다.
- `results/`에는 추천 목록, 구매 이력, 실험 결과가 저장된다.
- `results/figures/`에는 노트북에서 만든 그래프가 저장된다.
