import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
from PIL import Image, ImageDraw
import datetime

st.set_page_config(page_title="Streamlit 요소 예시", layout="centered")

st.title("📚 Streamlit 요소 예시 페이지")

st.write("아래는 단일 Streamlit 페이지에 넣을 수 있는 여러 요소들의 예시입니다.")

st.header("기본 텍스트와 마크다운")
st.markdown("**강조된 텍스트**, 일반 텍스트, 그리고 [링크](https://docs.streamlit.io) 표시 예시")
st.caption("각주 1: `st.markdown`과 `st.write`는 리치 텍스트와 마크다운을 렌더링합니다.")

st.subheader("인터랙티브 위젯")
agree = st.checkbox("동의합니까?")
if agree:
    st.success("동의하셨습니다.")
st.caption("각주 2: `st.checkbox`는 불리언 값을 반환합니다.")

choice = st.radio("선택지를 골라주세요:", ["A", "B", "C"])
st.info(f"선택: {choice}")
st.caption("각주 3: `st.radio`는 단일 선택을 제공합니다.")

option = st.selectbox("콤보박스 예시:", ["옵션1", "옵션2", "옵션3"])
st.caption("각주 4: `st.selectbox`는 드롭다운에서 하나를 선택하게 합니다.")

val = st.slider("값 범위 선택", 0, 100, 25)
st.write("슬라이더 값:", val)
st.caption("각주 5: `st.slider`는 정수/실수 범위 선택에 유용합니다.")

text = st.text_input("간단한 텍스트 입력", "여기에 입력")
st.caption("각주 6: `st.text_input`은 단일 행 텍스트를 입력받습니다.")

num = st.number_input("숫자 입력", value=10)
st.caption("각주 7: `st.number_input`은 수치 입력을 받습니다.")

date = st.date_input("날짜 선택", datetime.date.today())
st.caption("각주 8: `st.date_input`은 날짜 선택 위젯입니다.")

uploaded = st.file_uploader("파일 업로드 (이미지 등)")
if uploaded is not None:
    st.image(uploaded, caption="업로드된 파일 미리보기")
st.caption("각주 9: `st.file_uploader`는 파일을 업로드할 수 있게 합니다.")

st.subheader("레이아웃: 컬럼과 익스팬더")
col1, col2 = st.columns(2)
with col1:
    st.metric("온도", "21°C", "-1°C")
with col2:
    st.metric("습도", "68%", "+3%")
st.caption("각주 10: `st.columns`로 수평 레이아웃을 구성합니다.")

with st.expander("추가 설정 보기"):
    st.write("이곳에 고급 설정을 넣을 수 있습니다.")
st.caption("각주 11: `st.expander`는 토글 가능한 접이식 영역을 만듭니다.")

st.subheader("데이터와 차트")
df = pd.DataFrame(np.random.randn(50, 3), columns=["a", "b", "c"]).cumsum()
st.dataframe(df.head())
st.caption("각주 12: `st.dataframe`은 인터랙티브한 테이블을 표시합니다.")

chart = alt.Chart(df.reset_index()).transform_fold(
    ['a', 'b', 'c'], as_=['series', 'value']
).mark_line().encode(x='index:Q', y='value:Q', color='series:N')
st.altair_chart(chart, use_container_width=True)
st.caption("각주 13: Altair로 간단한 시계열 라인 차트를 그립니다.")

st.subheader("지도 (간단 예시)")
map_df = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [37.56, 126.97], columns=['lat', 'lon']
)
st.map(map_df)
st.caption("각주 14: `st.map`은 위도/경도 데이터프레임을 시각화합니다.")

st.subheader("이미지 생성 및 표시")
img = Image.new('RGB', (300, 80), color=(73, 109, 137))
draw = ImageDraw.Draw(img)
draw.text((10, 30), "Sample Image", fill=(255, 255, 0))
st.image(img, caption="PIL로 생성한 이미지")
st.caption("각주 15: `st.image`은 이미지(PIL, URL, ndarray)를 표시합니다.")

st.subheader("폼 예시")
with st.form(key='my_form'):
    name = st.text_input('이름')
    age = st.number_input('나이', min_value=0, max_value=120, value=30)
    submitted = st.form_submit_button('제출')
    if submitted:
        st.success(f"안녕하세요, {name}님! {age}세 확인되었습니다.")
st.caption("각주 16: `st.form`은 여러 입력을 모아 한 번에 제출합니다.")

st.subheader("사이드바 예시")
with st.sidebar:
    st.header("사이드바")
    sb_choice = st.selectbox("사이드바 선택", ['옵션 A', '옵션 B'])
    st.write("선택:", sb_choice)
st.caption("각주 17: `st.sidebar`로 보조 컨트롤을 배치합니다.")

st.markdown("---")
st.write("모든 각주 목록:")
st.write(
    "1. `st.markdown`/`st.write` — 텍스트와 마크다운 렌더링.\n"
    "2. `st.checkbox` — 불리언 입력.\n"
    "3. `st.radio` — 단일 선택.\n"
    "4. `st.selectbox` — 드롭다운 선택.\n"
    "5. `st.slider` — 값 범위 선택.\n"
    "6. `st.text_input` — 텍스트 입력.\n"
    "7. `st.number_input` — 숫자 입력.\n"
    "8. `st.date_input` — 날짜 선택.\n"
    "9. `st.file_uploader` — 파일 업로드.\n"
    "10. `st.columns` — 수평 레이아웃.\n"
    "11. `st.expander` — 접이식 영역.\n"
    "12. `st.dataframe` — 테이블 표시.\n"
    "13. Altair 차트 — 차트 시각화.\n"
    "14. `st.map` — 지도 시각화.\n"
    "15. `st.image` — 이미지 표시.\n"
    "16. `st.form` — 일괄 제출 폼.\n"
    "17. `st.sidebar` — 사이드바 컨트롤."
)

st.info("실행: 터미널에서 `streamlit run streamlit_app.py`를 실행하세요.")
