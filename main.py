# main.py
# '두근두근 급식실' 스트림릿 앱 (서버 메모리 공유 + 인기/비인기 카드 + 댓글 펼치기/접기)
# 글자 겹침 수정 버전
# 실행 방법(내 컴퓨터): streamlit run main.py

import threading
from datetime import datetime, timedelta, timezone

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="💙")

# 2. 디자인과 효과 (CSS)
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Jua&display=swap');

/* 앱 전체 글자에 폰트 적용 (아이콘용 span은 제외!) */
html, body, .stApp, .stApp p, .stApp div, .stApp button, .stApp h1, .stApp h2, .stApp h3,
.stApp span:not([data-testid="stIconMaterial"]) {
    font-family: 'Jua', sans-serif;
}

/* [겹침 수정 1] 아이콘은 원래 아이콘 폰트로 되돌려서 글자로 보이지 않게 함 */
.stApp [data-testid="stIconMaterial"],
.stApp .material-icons,
.stApp [class*="material-symbols"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
}

/* 펼침 칸 제목이 길어도 겹치지 않게 줄 간격 확보 */
[data-testid="stExpander"] summary {
    line-height: 1.6;
    gap: 8px;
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

/* ---------- 오늘의 인기 메뉴 카드 ---------- */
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
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background-color: #3A7BD5;
    color: white;
    border: none;
    border-radius: 20px;
    padding: 6px 18px;
    font-size: 1.2rem;
    box-shadow: 0 5px 0 #1E56A0;
    transition: transform 0.1s, box-shadow 0.1s, background-color 0.2s;
}
div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #5FA8F5;
    color: white;
    transform: translateY(-3px);
}
div.stButton > button:active,
div[data-testid="stFormSubmitButton"] > button:active {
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

/* ---------- 댓글 펼치기/접기 버튼: 작고 연한 파랑 ---------- */
[class*="st-key-toggle_"] button {
    background-color: #D6E6FA;
    color: #1E56A0;
    box-shadow: 0 3px 0 #A9C8EE;
    font-size: 1rem;
    padding: 4px 14px;
}
[class*="st-key-toggle_"] button:hover {
    background-color: #C2DAF7;
    color: #1E56A0;
}
[class*="st-key-toggle_"] button:active {
    background-color: #A9C8EE;
    color: #1E56A0;
    box-shadow: 0 0 0 #A9C8EE;
}

/* ---------- 댓글 영역 (겹침 수정 2: 줄 나누기 + 줄 간격) ---------- */
.comment-item {
    display: block;
    background-color: #EAF3FF;
    border-left: 4px solid #3A7BD5;
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 8px;
    color: #1E3A5F;
    line-height: 1.6;
    overflow-wrap: anywhere;      /* 긴 글이 칸 밖으로 넘치거나 겹치지 않게 줄바꿈 */
}
.comment-old {
    background-color: #F4F8FD;
    border-left-color: #A9C8EE;
}
.comment-head {
    display: flex;
    align-items: baseline;
    gap: 8px;
    margin-bottom: 4px;
    line-height: 1.4;
}
.comment-nick { color: #1E56A0; font-weight: bold; font-size: 1.05rem; }
.comment-time { color: #8A9BB0; font-size: 0.85rem; }
.comment-body { font-size: 1.1rem; line-height: 1.6; }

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

# 댓글 설정값
MAX_NICK = 10        # 닉네임 최대 글자 수
MAX_COMMENT = 100    # 댓글 최대 글자 수
SHOW_RECENT = 3      # 처음에 보여 줄 최신 댓글 개수


# 5. 모든 접속자가 함께 쓰는 서버 저장소 만들기
@st.cache_resource
def get_shared_votes():
    return {
        "hearts": {menu: 0 for menu in menu_images},
        "dislikes": {menu: 0 for menu in menu_images},
        "comments": {menu: [] for menu in menu_images},
        "lock": threading.Lock(),
    }


votes = get_shared_votes()

# 5-1. 메뉴별 '이전 댓글 펼침 여부'를 접속자마다 따로 기억하기 (처음엔 모두 접힘)
if "expanded" not in st.session_state:
    st.session_state["expanded"] = {menu: False for menu in menu_images}


# 6. 버튼을 눌렀을 때 실행될 함수들
def add_vote(menu_name, kind):
    with votes["lock"]:
        votes[kind][menu_name] += 1


def add_comment(menu_name, nickname, text):
    kst = timezone(timedelta(hours=9))
    now = datetime.now(kst).strftime("%H:%M")
    with votes["lock"]:
        votes["comments"][menu_name].append(
            {"nick": nickname, "text": text, "time": now}
        )


def toggle_expand(menu_name):
    # 펼침 상태를 반대로 바꿈 (True <-> False)
    st.session_state["expanded"][menu_name] = not st.session_state["expanded"][menu_name]


def escape_html(s):
    # < > & 기호가 HTML로 해석되지 않게 바꿔 줌
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def comment_html(c, old=False):
    # 댓글 하나를 보기 좋은 상자(HTML)로 만들어 줌
    # 윗줄: 닉네임 + 시간 / 아랫줄: 댓글 내용 (줄을 따로 나눠 겹침 방지)
    css = "comment-item comment-old" if old else "comment-item"
    return (
        f'<div class="{css}">'
        '<div class="comment-head">'
        f'<span class="comment-nick">{escape_html(c["nick"])}</span>'
        f'<span class="comment-time">{c["time"]}</span>'
        "</div>"
        f'<div class="comment-body">{escape_html(c["text"])}</div>'
        "</div>"
    )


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

# 9. 두 카드를 한 줄에 나란히 보여주기
card_left, card_right = st.columns(2)
with card_left:
    st.markdown(popular_html, unsafe_allow_html=True)
with card_right:
    st.markdown(unpopular_html, unsafe_allow_html=True)

# 10. 다른 친구들의 표와 댓글을 다시 불러오는 새로고침 버튼
st.button("🔄 다른 친구들의 표·댓글 새로고침", key="refresh")

# 11. 메뉴를 한 줄씩 보여주기 (+ 줄 아래에 댓글 칸)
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

    # ----- 댓글 칸 -----
    menu_comments = votes["comments"][menu]
    total = len(menu_comments)

    with st.expander(f"💬 댓글 {total}개"):
        if total == 0:
            st.caption("아직 댓글이 없어요. 첫 댓글을 남겨 보세요!")
        else:
            # 최신 댓글이 앞에 오도록 뒤집은 리스트를 만듦
            newest_first = list(reversed(menu_comments))
            recent = newest_first[:SHOW_RECENT]   # 최신 3개
            older = newest_first[SHOW_RECENT:]    # 나머지(이전 댓글)

            # (1) 최신 댓글 3개는 항상 보여 주기
            for c in recent:
                st.markdown(comment_html(c), unsafe_allow_html=True)

            # (2) 이전 댓글이 있을 때만 펼치기/접기 버튼과 목록 보여주기
            if older:
                is_open = st.session_state["expanded"][menu]
                label = (
                    "▲ 이전 댓글 접기"
                    if is_open
                    else f"▼ 이전 댓글 {len(older)}개 펼치기"
                )
                st.button(
                    label,
                    key=f"toggle_{menu}",   # toggle_ 로 시작해야 연한 파랑 CSS가 적용돼요
                    on_click=toggle_expand,
                    args=(menu,),
                )
                if is_open:
                    for c in older:
                        st.markdown(comment_html(c, old=True), unsafe_allow_html=True)

        # (3) 댓글 쓰기: 닉네임과 내용을 입력하는 폼
        with st.form(key=f"form_{menu}", clear_on_submit=True):
            nickname = st.text_input(
                "닉네임", max_chars=MAX_NICK, key=f"nick_{menu}",
                placeholder="예: 급식왕",
            )
            text = st.text_input(
                "댓글", max_chars=MAX_COMMENT, key=f"text_{menu}",
                placeholder="이 메뉴에 대한 생각을 적어 보세요",
            )
            submitted = st.form_submit_button("댓글 등록")

        if submitted:
            nickname = nickname.strip()
            text = text.strip()
            if not nickname or not text:
                st.warning("닉네임과 댓글을 모두 입력해 주세요.")
            else:
                add_comment(menu, nickname, text)
                st.rerun()
