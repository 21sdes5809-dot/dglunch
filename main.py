# main.py
# '두근두근 급식실' 스트림릿 앱 (파란 디자인 + 인기 메뉴 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💙")

# 2. 파란 계열 디자인 (CSS)
# CSS는 웹페이지의 색, 글자 모양, 간격을 꾸미는 코드입니다.
st.markdown(
    """
    <style>
    /* 전체 배경: 아주 연한 하늘색 */
    .stApp {
        background-color: #F0F7FF;
    }

    /* 제목: 진한 파랑 + 가운데 정렬 */
    h1 {
        color: #1E56A0;
        text-align: center;
    }

    /* 부제목: 중간 파랑 + 가운데 정렬 */
    h2, h3 {
        color: #2F6DB5;
    }
    .sub-title {
        text-align: center;
        color: #3A7BD5;
        font-size: 1.2rem;
        margin-bottom: 1.5rem;
    }

    /* 오늘의 인기 메뉴 상자 */
    .popular-box {
        background: linear-gradient(90deg, #3A7BD5, #5FA8F5);
        color: white;
        padding: 18px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.3rem;
        font-weight: bold;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 10px rgba(58, 123, 213, 0.3);
    }

    /* 메뉴 한 줄을 감싸는 흰색 카드 */
    div[data-testid="stHorizontalBlock"] {
        background-color: white;
        padding: 10px 14px;
        border-radius: 14px;
        border: 1px solid #D6E6FA;
        align-items: center;
        margin-bottom: 8px;
    }

    /* 하트 버튼: 파란색 */
    div.stButton > button {
        background-color: #3A7BD5;
        color: white;
        border: none;
        border-radius: 20px;
        padding: 6px 18px;
        font-weight: bold;
    }
    div.stButton > button:hover {
        background-color: #1E56A0;
        color: white;
    }

    /* 그림 모서리 둥글게 */
    img {
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목
st.title("두근두근 급식실")
st.markdown('<div class="sub-title">12월 3일(목) 점심 메뉴</div>', unsafe_allow_html=True)

# 4. 점심 메뉴와 그림 주소 (딕셔너리: "메뉴 이름": "그림 주소")
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수를 저장할 공간 만들기
# 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 만듭니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}


# 6. 하트 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 올립니다.
    st.session_state["hearts"][menu_name] += 1


# 7. 오늘의 인기 메뉴 보여주기
hearts = st.session_state["hearts"]
max_hearts = max(hearts.values())  # 가장 큰 하트 수

if max_hearts > 0:
    # 하트 수가 가장 많은 메뉴들을 모두 찾습니다. (동점이면 여러 개)
    top_menus = [menu for menu, count in hearts.items() if count == max_hearts]
    top_text = ", ".join(top_menus)
    st.markdown(
        f'<div class="popular-box">🏆 오늘의 인기 메뉴: {top_text} (💙 {max_hearts})</div>',
        unsafe_allow_html=True,
    )
else:
    # 아직 하트가 하나도 없을 때 안내 문구
    st.markdown(
        '<div class="popular-box">🏆 오늘의 인기 메뉴: 아직 없어요. 하트를 눌러 주세요!</div>',
        unsafe_allow_html=True,
    )

# 8. 메뉴를 한 줄씩 보여주기
for menu, image_url in menu_images.items():
    # 화면을 세 칸으로 나눔 (왼쪽: 그림, 가운데: 메뉴 이름, 오른쪽: 버튼)
    col_img, col_name, col_btn = st.columns([1, 2, 1])

    # 왼쪽 칸: 메뉴 그림
    with col_img:
        st.image(image_url, width=100)

    # 가운데 칸: 메뉴 이름
    with col_name:
        st.write(f"### {menu}")

    # 오른쪽 칸: 하트 버튼 (버튼에 현재 하트 수 표시)
    with col_btn:
        st.button(
            f"💙 {hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )
