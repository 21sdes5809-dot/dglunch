# main.py
# '두근두근 급식실' 스트림릿 앱 (큰 인기 메뉴 카드 + 눌림 효과 + 싫어요 버튼)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="💙")

# 2. 디자인과 효과 (CSS)
st.markdown(
    """
<style>
.stApp { background-color: #F0F7FF; }
h1 { color: #1E56A0; text-align: center; }
h2, h3 { color: #2F6DB5; }

.sub-title {
    text-align: center;
    color: #3A7BD5;
    font-size: 1.2rem;
    margin-bottom: 1.5rem;
}

/* ---------- 애니메이션 정의 ---------- */
/* 배경 그라데이션이 흐르는 효과 */
@keyframes flow {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
/* 카드가 둥실둥실 떠다니는 효과 */
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50%      { transform: translateY(-8px); }
}
/* 빛이 지나가는 효과 */
@keyframes shine {
    0%   { left: -60%; }
    100% { left: 140%; }
}
/* 빛나는 테두리(숨쉬는 느낌) 효과 */
@keyframes glow {
    0%, 100% { box-shadow: 0 10px 30px rgba(30, 86, 160, 0.40); }
    50%      { box-shadow: 0 16px 50px rgba(95, 168, 245, 0.85); }
}
/* 반짝이 장식이 깜빡이는 효과 */
@keyframes twinkle {
    0%, 100% { opacity: 0.2; transform: scale(0.8); }
    50%      { opacity: 1;   transform: scale(1.3); }
}
/* 하트 수가 콩콩 뛰는 효과 */
@keyframes beat {
    0%, 100% { transform: scale(1); }
    50%      { transform: scale(1.18); }
}

/* ---------- 오늘의 인기 메뉴 카드 (크게!) ---------- */
.popular-box {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #1E56A0, #3A7BD5, #5FA8F5, #3A7BD5);
    background-size: 300% 300%;
    animation: flow 6s ease infinite, float 3s ease-in-out infinite, glow 2.5s ease-in-out infinite;
    color: white;
    padding: 70px 24px;          /* 위아래 여백을 크게 */
    min-height: 300px;           /* 카드 최소 높이를 크게 */
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    border-radius: 28px;
    text-align: center;
    margin-bottom: 2rem;
    border: 3px solid rgba(255, 255, 255, 0.6);
}

/* 지나가는 빛 */
.popular-box::after {
    content: "";
    position: absolute;
    top: 0;
    left: -60%;
    width: 40%;
    height: 100%;
    background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,0.5), rgba(255,255,255,0));
    transform: skewX(-20deg);
    animation: shine 3.5s ease-in-out infinite;
}

/* 모서리 반짝이 장식 */
.sparkle {
    position: absolute;
    font-size: 1.8rem;
    animation: twinkle 2s ease-in-out infinite;
}
.sp1 { top: 14%; left: 8%; }
.sp2 { top: 18%; right: 9%; animation-delay: 0.6s; }
.sp3 { bottom: 16%; left: 12%; animation-delay: 1.1s; }
.sp4 { bottom: 14%; right: 8%; animation-delay: 1.6s; }

.popular-label {
    font-size: 1.4rem;
    letter-spacing: 4px;
    opacity: 0.95;
    margin-bottom: 14px;
}
.popular-name {
    font-size: 3rem;
    font-weight: 800;
    text-shadow: 0 3px 8px rgba(0, 0, 0, 0.3);
    line-height: 1.3;
}
.popular-count {
    margin-top: 18px;
    font-size: 1.6rem;
    background-color: rgba(255, 255, 255, 0.25);
    padding: 8px 26px;
    border-radius: 30px;
    animation: beat 1.2s ease-in-out infinite;
}

/* ---------- 메뉴 한 줄 카드 ---------- */
div[data-testid="stHorizontalBlock"] {
    background-color: white;
    padding: 10px 14px;
    border-radius: 14px;
    border: 1px solid #D6E6FA;
    align-items: center;
    margin-bottom: 8px;
}

/* ---------- 버튼 공통 + 눌리는 효과 ---------- */
div.stButton > button {
    background-color: #3A7BD5;
    color: white;
    border: none;
    border-radius: 20px;
    padding: 6px 18px;
    font-weight: bold;
    box-shadow: 0 5px 0 #1E56A0;       /* 아래쪽 두께감 */
    transition: transform 0.1s, box-shadow 0.1s, background-color 0.2s;
}
/* 마우스를 올리면 살짝 떠오름 */
div.stButton > button:hover {
    background-color: #5FA8F5;
    color: white;
    transform: translateY(-3px);
}
/* 누르는 동안 푹 눌림 */
div.stButton > button:active {
    background-color: #1E56A0;
    color: white;
    transform: translateY(5px) scale(0.92);
    box-shadow: 0 0 0 #1E56A0;
}

/* ---------- 싫어요 버튼: 회색 계열로 구분 ---------- */
[class*="st-key-dislike_"] button {
    background-color: #8A9BB0;
    box-shadow: 0 5px 0 #5F6F82;
}
[class*="st-key-dislike_"] button:hover {
    background-color: #A3B1C2;
}
[class*="st-key-dislike_"] button:active {
    background-color: #5F6F82;
    box-shadow: 0 0 0 #5F6F82;
}

img { border-radius: 12px; }
</style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목
st.title("두근두근 급식실")
st.markdown('<div class="sub-title">12월 3일(목) 점심 메뉴</div>', unsafe_allow_html=True)

# 4. 점심 메뉴와 그림 주소
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수와 싫어요 수를 저장할 공간 (처음 실행할 때만 0으로 시작)
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}
if "dislikes" not in st.session_state:
    st.session_state["dislikes"] = {menu: 0 for menu in menu_images}


# 6. 버튼을 눌렀을 때 실행될 함수들
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


def add_dislike(menu_name):
    st.session_state["dislikes"][menu_name] += 1


# 7. 오늘의 인기 메뉴 카드
# (HTML은 들여쓰기 없이 한 줄로 만들어야 화면에 글자로 깨져 보이지 않습니다.)
hearts = st.session_state["hearts"]
dislikes = st.session_state["dislikes"]
max_hearts = max(hearts.values())

sparkles = (
    '<span class="sparkle sp1">✨</span>'
    '<span class="sparkle sp2">⭐</span>'
    '<span class="sparkle sp3">⭐</span>'
    '<span class="sparkle sp4">✨</span>'
)

if max_hearts > 0:
    # 하트가 가장 많은 메뉴 찾기 (동점이면 모두 표시)
    top_menus = [menu for menu, count in hearts.items() if count == max_hearts]
    top_text = ", ".join(top_menus)
    card_html = (
        '<div class="popular-box">'
        + sparkles
        + '<div class="popular-label">🏆 오늘의 인기 메뉴 🏆</div>'
        + f'<div class="popular-name">{top_text}</div>'
        + f'<div class="popular-count">💙 {max_hearts}</div>'
        + "</div>"
    )
else:
    card_html = (
        '<div class="popular-box">'
        + sparkles
        + '<div class="popular-label">🏆 오늘의 인기 메뉴 🏆</div>'
        + '<div class="popular-name">아직 없어요</div>'
        + '<div class="popular-count">하트를 눌러 주세요!</div>'
        + "</div>"
    )

st.markdown(card_html, unsafe_allow_html=True)

# 8. 메뉴를 한 줄씩 보여주기
for menu, image_url in menu_images.items():
    # 네 칸: 그림 / 메뉴 이름 / 하트 버튼 / 싫어요 버튼
    col_img, col_name, col_heart, col_dislike = st.columns([1, 2, 1, 1])

    with col_img:
        st.image(image_url, width=100)

    with col_name:
        st.write(f"### {menu}")

    with col_heart:
        st.button(
            f"💙 {hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )

    with col_dislike:
        st.button(
            f"👎 {dislikes[menu]}",
            key=f"dislike_{menu}",   # key가 dislike_로 시작해야 회색 CSS가 적용돼요
            on_click=add_dislike,
            args=(menu,),
        )
