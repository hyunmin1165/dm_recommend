"""저장된 추천 목록과 구매 이력을 고객 ID로 조회한다."""
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

import pandas as pd

RES = Path(__file__).resolve().parent / "results"
RECS = RES / "g2_recommendations_test.parquet"
HIST = RES / "purchase_history_test.parquet"
SECTIONS = {
    "새로 추천하는 상품": "아직 사지 않은 상품 (신규 상품 추천용 가중치)",
    "다음 주문 예상 상품": "이미 산 상품 포함 (다음 주문 예측용 가중치)",
}


def make_table(parent, columns, widths, height):
    table = ttk.Treeview(parent, columns=columns, show="headings", height=height)
    for col, width in zip(columns, widths):
        table.heading(col, text=col)
        table.column(col, width=width, anchor="w")
    return table


def fill(table, rows):
    table.delete(*table.get_children())
    for row in rows:
        table.insert("", "end", values=row)


class App:
    def __init__(self, root):
        self.recs = pd.read_parquet(RECS)
        self.hist = pd.read_parquet(HIST)
        customers = [str(int(c)) for c in sorted(self.recs["customer"].unique())]

        root.title("Online Retail 상품 추천 (Item-based CF + Apriori + k-means)")

        top = ttk.Frame(root, padding=8)
        top.pack(fill="x")
        ttk.Label(top, text="고객 ID").pack(side="left")
        self.customer = ttk.Combobox(top, values=customers, width=12)
        self.customer.pack(side="left", padx=6)
        self.customer.set(customers[0])
        self.customer.bind("<<ComboboxSelected>>", lambda e: self.show())
        self.customer.bind("<Return>", lambda e: self.show())
        ttk.Button(top, text="조회", command=self.show).pack(side="left")
        self.summary = ttk.Label(top, text="")
        self.summary.pack(side="left", padx=16)

        ttk.Label(root, text="추천 시점(2011-10-01) 이전에 자주 산 상품", padding=(8, 4)).pack(anchor="w")
        self.hist_table = make_table(root, ("상품", "구매한 주문 수", "마지막 구매일"), (420, 110, 110), 6)
        self.hist_table.pack(fill="x", padx=8)

        body = ttk.Frame(root, padding=8)
        body.pack(fill="both", expand=True)
        self.rec_tables = {}
        for section, note in SECTIONS.items():
            frame = ttk.LabelFrame(body, text=f"{section} — {note}", padding=4)
            frame.pack(side="left", fill="both", expand=True, padx=4)
            table = make_table(frame, ("순위", "상품", "추천 근거", "실제 구매"), (40, 260, 200, 70), 10)
            table.pack(fill="both", expand=True)
            self.rec_tables[section] = table

        ttk.Label(root, text="'추천 근거'는 결합 점수에 가장 크게 기여한 알고리즘이다. "
                             "'실제 구매'는 고객의 다음 주문에 그 상품이 있었다는 뜻이다 (평가용 정보).",
                  padding=(8, 0, 8, 8)).pack(anchor="w")
        self.show()

    def show(self):
        try:
            customer = float(self.customer.get())
        except ValueError:
            messagebox.showwarning("입력 오류", "고객 ID는 숫자로 입력하세요.")
            return
        r = self.recs[self.recs["customer"] == customer]
        if r.empty:
            messagebox.showwarning("조회 실패", "추천 결과가 없는 고객입니다.")
            return

        h = self.hist[self.hist["customer"] == customer].sort_values(["orders", "last_date"], ascending=False)
        fill(self.hist_table, [(x.description, x.orders, str(x.last_date)[:10]) for x in h.head(6).itertuples()])

        hits = []
        for section in SECTIONS:
            t = r[r["section"] == section].sort_values("rank")
            fill(self.rec_tables[section],
                 [(x.rank, x.description, x.reason, "O" if x.in_next_order else "") for x in t.itertuples()])
            hits.append(int(t["in_next_order"].sum()))
        self.summary.config(text=f"이전에 산 상품 {len(h)}종   |   실제 구매: 새로 추천 {hits[0]}/10, 다음 주문 예상 {hits[1]}/10")


if __name__ == "__main__":
    missing = [p.name for p in (RECS, HIST) if not p.exists()]
    if missing:
        raise SystemExit(f"결과 파일이 없습니다({', '.join(missing)}). 먼저 Online_Retail_Recommender.ipynb를 실행하세요.")
    root = tk.Tk()
    App(root)
    root.mainloop()
