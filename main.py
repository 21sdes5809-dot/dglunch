# main.py
# '두근두근 급식실' 스트림릿 앱 (서버 메모리 공유 + 인기/비인기 카드 한 줄 배치)
# 실행 방법(내 컴퓨터): streamlit run main.py

import threading

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="💙")

# 2. 디자인과 효과 (CSS)
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Jua&display=swap');

html, body, .stApp, .stApp p, .stApp div, .stApp span, .stApp button, .stApp h1, .stApp h2, .stApp h3 {
    font-family: 'Jua', sans-serif;
}

.stApp { background-color: #F0F7FF; }

h1 {
    color: #1E56A0;
    text-align: center;
    font-size: 4rem !important;
    font-weight: 400 !important;
    letter-spacing: 2px;
    text-shadow: 2px 3px 0 #D6E6FA;
}
h2, h3 { color: #2F6DB5; }

div[data-testid="stHorizontalBlock"] h3 {
    font-size: 1.8rem !important;
    font-weight: 400 !important;
}

.sub-title {
    text-align: center;
    color: #3A7BD5;
    font-size: 1.6rem;
    margin-bottom: 1.5rem;
}

/* ---------- 애니메이션 정의 ---------- */
@keyframes flow {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50%      { transform: translateY(-8px); }
}
@keyframes shine {
    0%   { left: -60%; }
    100% { left: 140%; }
}
@keyframes glow {
    0%, 100% { box-shadow: 0 10px 30px rgba(30, 86, 160, 0.40); }
    50%      { box-shadow: 0 16px 50px rgba(95, 168, 245, 0.85); }
}
@keyframes twinkle {
    0%, 100% { opacity: 0.2; transform: scale(0.8); }
    50%      { opacity: 1;   transform: scale(1.3); }
}
@keyframes beat {
    0%, 100% { transform: scale(1); }
    50%      { transform: scale(1.18); }
}

/* ---------- 오늘의 인기 메뉴 카드 (반쪽 너비용으로 크기 조정) ---------- */
.popular-box {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #1E56A0, #3A7BD5, #5FA8F5, #3A7BD5);
    background-size: 300% 300%;
    animation: flow 6s ease infinite, float 3s ease-in-out infinite, glow 2.5s ease-in-out infinite;
    color: white;
    padding: 30px 14px;
    min-height: 240px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    border-radius: 24px;
    text-align: center;
    margin-bottom: 1.5rem;
    border: 3px solid rgba(255, 255, 255, 0.6);
}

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

/* ---------- 오늘의 비인기 메뉴 카드 (회색빛) ---------- */
.unpopular-box {
    background: linear-gradient(120deg, #5F6F82, #8A9BB0, #A3B1C2, #8A9BB0);
    background-size: 300% 300%;
    animation: flow 6s ease infinite, float 3s ease-in-out infinite;
    box-shadow: 0 10px 30px rgba(95, 111, 130, 0.4);
}

.sparkle {
    position: absolute;
    font-size: 1.4rem;
    animation: twinkle 2s ease-in-out infinite;
}
.sp1 { top: 10%; left: 8%; }
.sp2 { top: 12%; right: 9%; animation-delay: 0.6s; }
.sp3 { bottom: 10%; left: 10%; animation-delay: 1.1s; }
.sp4 { bottom: 10%; right: 8%; animation-delay: 1.6s; }

.popular-label {
    font-size: 1.2rem;
    letter-spacing: 2px;
    opacity: 0.95;
    margin-bottom: 10px;
}
.popular-name {
    font-size: 2rem;
    font-weight: 400;
    text-shadow: 0 3px 8px rgba(0, 0, 0, 0.3);
    line-height: 1.3;
    word-break: keep-all;
}
.popular-count {
    margin-top: 14px;
    font-size: 1.4rem;
    background-color: rgba(255, 255, 255, 0.25);
    padding: 6px 20px;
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

/* 인기/비인기 카드가 들어있는 줄은 흰색 배경 카드 모양을 없앰 */
div[data-testid="stHorizontalBlock"]:has(.popular-box) {
    background-color: transparent;
    border: none;
    padding: 0;
    align-items: stretch;
}

/* ---------- 버튼 공통 + 눌리는 효과 ---------- */
div.stButton > button {
    background-color: #3A7BD5;
    color: white;
    border: none;
    border-radius: 20px;
    padding: 6px 18px;
    font-size: 1.2rem;
    box-shadow: 0 5px 0 #1E56A0;
    transition: transform 0.1s, box-shadow 0.1s, background-color 0.2s;
}
div.stButton > button:hover {
    background-color: #5FA8F5;
    color: white;
    transform: translateY(-3px);
}
div.stButton > button:active {
    background-color: #1E56A0;
    color: white;
    transform: translateY(5px) scale(0.92);
    box-shadow: 0 0 0 #1E56A0;
}

/* ---------- 싫어요 버튼: 회색 계열 ---------- */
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


# 5. 모든 접속자가 함께 쓰는 서버 저장소 만들기
# st.cache_resource: 서버에서 딱 한 번만 만들고, 모든 접속자가 같은 것을 공유합니다.
# lock(자물쇠): 두 사람이 동시에 눌러도 숫자가 꼬이지 않게 한 명씩 차례로 처리합니다.
@st.cache_resource
def get_shared_votes():
    return {
        "hearts": {menu: 0 for menu in menu_images},
        "dislikes": {menu: 0 for menu in menu_images},
        "lock": threading.Lock(),
    }


votes = get_shared_votes()


# 6. 버튼을 눌렀을 때 실행될 함수
def add_vote(menu_name, kind):
    with votes["lock"]:
        votes[kind][menu_name] += 1


# 7. 현재 표 수 (모든 접속자의 표가 합쳐진 값)
hearts = votes["hearts"]
dislikes = votes["dislikes"]

# 8. 오늘의 인기 메뉴 / 비인기 메뉴 카드 만들기
sparkles = (
    '<span class="sparkle sp1">✨</span>'
    '<span class="sparkle sp2">⭐</span>'
    '<span class="sparkle sp3">⭐</span>'
    '<span class="sparkle sp4">✨</span>'
)

# 인기 메뉴: 하트가 가장 많은 메뉴 (동점이면 모두 표시)
max_hearts = max(hearts.values())
if max_hearts > 0:
    top_text = ", ".join(m for m, c in hearts.items() if c == max_hearts)
    popular_html = (
        '<div class="popular-box">'
        + sparkles
        + '<div class="popular-label">🏆 오늘의 인기 메뉴 🏆</div>'
        + f'<div class="popular-name">{top_text}</div>'
        + f'<div class="popular-count">💙 {max_hearts}</div>'
        + "</div>"
    )
else:
    popular_html = (
        '<div class="popular-box">'
        + sparkles
        + '<div class="popular-label">🏆 오늘의 인기 메뉴 🏆</div>'
        + '<div class="popular-name">아직 없어요</div>'
        + '<div class="popular-count">하트를 눌러 주세요!</div>'
        + "</div>"
    )

# 비인기 메뉴: 싫어요가 가장 많은 메뉴 (동점이면 모두 표시)
max_dislikes = max(dislikes.values())
if max_dislikes > 0:
    bottom_text = ", ".join(m for m, c in dislikes.items() if c == max_dislikes)
    unpopular_html = (
        '<div class="popular-box unpopular-box">'
        + '<div class="popular-label">😢 오늘의 비인기 메뉴 😢</div>'
        + f'<div class="popular-name">{bottom_text}</div>'
        + f'<div class="popular-count">👎 {max_dislikes}</div>'
        + "</div>"
    )
else:
    unpopular_html = (
        '<div class="popular-box unpopular-box">'
        + '<div class="popular-label">😢 오늘의 비인기 메뉴 😢</div>'
        + '<div class="popular-name">아직 없어요</div>'
        + '<div class="popular-count">모두가 잘 먹어요!</div>'
        + "</div>"
    )

# 9. 두 카드를 한 줄에 나란히 보여주기 (st.columns로 화면을 좌우 두 칸으로 나눔)
card_left, card_right = st.columns(2)
with card_left:
    st.markdown(popular_html, unsafe_allow_html=True)
with card_right:
    st.markdown(unpopular_html, unsafe_allow_html=True)

# 10. 다른 친구들의 표를 다시 불러오는 새로고침 버튼
st.button("🔄 다른 친구들의 표 새로고침", key="refresh")

# 11. 메뉴를 한 줄씩 보여주기
for menu, image_url in menu_images.items():
    col_img, col_name, col_heart, col_dislike = st.columns([1, 2, 1, 1])

    with col_img:
        st.image(image_url, width=100)

    with col_name:
        st.write(f"### {menu}")

    with col_heart:
        st.button(
            f"💙 {hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_vote,
            args=(menu, "hearts"),
        )

    with col_dislike:
        st.button(
            f"👎 {dislikes[menu]}",
            key=f"dislike_{menu}",
            on_click=add_vote,
            args=(menu, "dislikes"),
        )
