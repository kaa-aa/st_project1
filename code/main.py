import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="wide")
st.markdown("### 🎀 유카타 20~60대 캐릭터 막대 분석")

emo = {"20대": "🐰", "30대": "🐱", "40대": "🐻", "50대": "🦊", "60대": "🐼"}
d1 = pd.DataFrame({"항목": ["남색", "검정", "보라", "핑크", "하늘", "파랑", "빨강", "흰색", "초록"], "20대": [8, 5, 3, 8, 7, 4, 5, 2, 1], "30대": [12, 7, 6, 6, 5, 5, 4, 2, 2], "40대": [10, 6, 6, 4, 4, 4, 3, 2, 2], "50대": [7, 4, 4, 2, 2, 2, 2, 1, 1], "60대": [4, 2, 3, 1, 1, 1, 1, 0, 1]})
d2 = pd.DataFrame({"항목": ["무지", "벚꽃", "동백", "모란", "나비", "창포", "봉황", "송죽매", "부채"], "20대": [9, 8, 7, 6, 4, 1, 1, 1, 1], "30대": [10, 8, 6, 6, 4, 2, 2, 2, 2], "40대": [7, 6, 5, 5, 2, 3, 2, 2, 2], "50대": [4, 4, 3, 3, 1, 2, 2, 2, 2], "60대": [2, 2, 2, 2, 1, 1, 1, 1, 1]})
d3 = pd.DataFrame({"항목": ["남색", "검정", "파랑", "하늘", "보라", "흰색", "초록", "핑크", "빨강"], "20대": [14, 7, 6, 7, 3, 5, 2, 4, 2], "30대": [18, 8, 7, 6, 5, 4, 3, 2, 1], "40대": [16, 6, 6, 4, 5, 3, 2, 1, 1], "50대": [11, 4, 4, 2, 3, 1, 1, 0, 0], "60대": [7, 2, 2, 1, 2, 1, 1, 0, 0]})

m = st.sidebar.radio("연도", ["2021년", "2025년"])
ages = ["20대", "30대", "40대", "50대", "60대"]
s = st.sidebar.multiselect("연령대", ages, default=ages)

def plot(df, title):
    t = df.copy()
    t["합계"] = t[s].sum(axis=1)
    t = t.sort_values("합계", ascending=False)
    rows = []
    for _, r in t.iterrows():
        for a in s:
            for i in range(1, int(r[a]) + 1):
                rows.append({"항목": r["항목"], "연령대": a, "x": i, "캐릭터": emo[a], "수치": r[a]})
    ml = pd.DataFrame(rows)
    c1, c2 = st.columns([3, 2])
    with c1:
        c = alt.Chart(ml).mark_text(size=14).encode(
            x=alt.X("x:Q", title="캐릭터 수 (1개=1표)"),
            y=alt.Y("항목:N", sort=t["항목"].tolist(), title=None),
            yOffset=alt.YOffset("연령대:N", sort=s),
            text="캐릭터:N", tooltip=["항목", "연령대", "수치"]
        ).properties(title=f"{title} (🐰20 🐱30 🐻40 🦊50 🐼60)", height=620).interactive()
        st.altair_chart(c, use_container_width=True)
    with c2:
        st.dataframe(t[["항목", "합계"] + s], hide_index=True, height=580)
    st.divider()

if s:
    if "2021" in m:
        plot(d1, "2021년 색상")
        plot(d2, "2021년 무늬")
    else: plot(d3, "2025년 색상")
