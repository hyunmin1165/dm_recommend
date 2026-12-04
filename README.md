# Online Retail 상품 추천

UCI Online Retail의 주문 기록을 바탕으로 고객별 상품을 추천한다. Item-based CF, Apriori, k-means의 점수를 결합해 고객이 아직 구매하지 않은 상품 10개와 다음 주문에 담길 만한 상품 10개를 제시한다. 신규 상품 추천을 주 평가로, 재구매를 포함한 다음 주문 예측을 보조 평가로 삼는다.

## 팀원

6팀 — 김현민, 송기은, 송정원

## 실행 환경

- Python 3.12
- VS Code의 Python, Jupyter 확장

프로젝트 폴더에서 가상 환경을 만들고 필요한 패키지를 설치한다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 실행 방법

1. [UCI Online Retail 데이터 (Daqing Chen, CC BY 4.0)](https://archive.ics.uci.edu/dataset/352/online+retail) 페이지에서 다운로드한 ZIP을 풀고, `Online Retail.xlsx`를 `data/raw/Online Retail.xlsx`에 둔다.
2. VS Code에서 저장소 폴더를 열고 `Online_Retail_Recommender.ipynb`를 연다. `.venv`의 Python을 커널로 선택하고 **모두 실행**을 누른다. 전처리부터 실험, 표·그래프 생성, 고객별 추천 저장까지 위에서부터 실행된다.
3. 노트북 실행이 끝나면 아래 명령으로 추천 화면을 열고 고객 ID를 선택한다.

```powershell
.\.venv\Scripts\python.exe gui.py
```

## 저장소 구조

- `Online_Retail_Recommender.ipynb`에서 데이터 준비, 모델 비교, 성능 평가, 추천 결과 생성을 실행한다.
- `gui.py`에서 저장된 추천 목록과 구매 이력을 고객 ID로 조회한다.
- `requirements.txt`에 Python 패키지 버전을 지정한다.
- `data/raw/`에 원본 Excel 파일을 둔다.
- `data/processed/`에는 노트북이 만든 원본 캐시와 전처리 데이터가 저장된다.
- `results/`에는 추천 목록, 구매 이력, 실험 결과가 저장된다.
- `results/figures/`에는 노트북에서 만든 그래프가 저장된다.

보고서의 신규 상품 추천 및 다음 주문 예측 성능표는 `results/g2_single_test_results.csv`에서, 모델 간 점수 차이와 신뢰구간은 `results/g2_single_test_vs.csv`에서 확인할 수 있다.

## 생성형 AI 사용 내역

| 사용 시기 | 도구 | 용도 및 영향을 받은 부분 |
| --- | --- | --- |
| 2026년 11월 15~17일 | ChatGPT 및 Codex (OpenAI) | 초기 데이터 집계와 실험 설계, `Online_Retail_Recommender.ipynb` 코드 검토 |
| 2026년 11월 15~17일 | Claude Code (Anthropic) | 노트북의 모델 구현과 실험, 보고서 초안 작성 지원 |
| 2026년 11월 23일 | Antigravity (Google DeepMind, Gemini) | 보고서 구성, 참고문헌 확인, Word 편집 지원 |
| 2026년 12월 초 | Codex (OpenAI) | 노트북 결과표 표시 수정과 재실행, 보고서의 결과 해석 검토, README 정리 |

새 커널에서 노트북을 처음부터 실행하고, 평가 지표와 신규 추천 후보 제외 조건을 예제로 확인하였다. 보고서의 주요 성능값은 실행 결과 CSV와 대조하였다. 수정한 추가 실험 결과표의 값과 행 순서도 CSV와 대조하였다.
