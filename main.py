# 필요한 라이브러리를 불러옵니다.
import random  # 하트의 위치와 크기를 무작위로 정하기 위해 사용합니다.
from datetime import datetime, timedelta, timezone  # 현재 한국 시각을 구하기 위해 사용합니다.
import streamlit as st

# 1. 웹 페이지의 기본 설정(브라우저 탭 제목과 아이콘)을 지정합니다.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",
)

# 2. 현재 한국 시각(KST, UTC+9)을 구해서 보기 좋게 글자로 만듭니다.
KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
am_pm = "오전" if now.hour < 12 else "오후"
hour_12 = now.hour % 12 or 12  # 0시나 12시는 12로 표시합니다.
current_time_str = f"{am_pm} {hour_12}:{now.minute:02d}"

# 3. 앱 상단에 제목, 날짜, 현재 시각을 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader(f"📅 12월 3일(목) 점심 메뉴  |  ⏰ {current_time_str}")
st.caption("좋아하는 메뉴 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 보기 좋게 구분선을 그립니다.

# 4. 오늘의 급식 메뉴 이름과 그림 주소를 딕셔너리(사전) 형태로 묶어서 저장합니다.
# 형태: "메뉴 이름": "그림 주소(URL)"
MENU_ITEMS = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 상태(session_state)를 초기화합니다.
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 하트 수와 효과 상태를 st.session_state에 저장해 둡니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in MENU_ITEMS}

if "show_effect" not in st.session_state:
    st.session_state.show_effect = False  # 하트 효과를 보여 줄지 여부

if "effect_id" not in st.session_state:
    st.session_state.effect_id = 0  # 버튼을 누를 때마다 애니메이션을 새로 실행하기 위한 번호

if "last_liked_menu" not in st.session_state:
    st.session_state.last_liked_menu = ""  # 방금 하트를 누른 메뉴 이름


# 6. 버튼을 눌렀을 때 실행되는 함수입니다.
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1
    st.session_state.last_liked_menu = menu_name
    st.session_state.effect_id += 1
    st.session_state.show_effect = True


# 7. 화면 아래에서 하트가 떠오르는 애니메이션을 만드는 함수입니다.
def show_heart_effect(menu_name, effect_id):
    # 오른쪽 아래에 짧은 알림(토스트 메시지)을 띄웁니다.
    st.toast(f"'{menu_name}'에 하트를 눌렀어요!", icon="💖")

    # 띄울 하트 이모지 종류를 정합니다.
    heart_emojis = ["❤️", "💖", "💗", "💕", "💓"]

    # 무작위 위치와 크기로 하트 12개를 HTML 태그로 만듭니다.
    hearts_html = ""
    for _ in range(12):
        emoji = random.choice(heart_emojis)
        left_pos = random.randint(10, 90)          # 가로 위치 (10% ~ 90%)
        delay = round(random.uniform(0, 0.4), 2)   # 출발 시간 차이 (0초 ~ 0.4초)
        size = round(random.uniform(1.5, 2.8), 1)  # 하트 크기

        hearts_html += (
            f'<div class="floating-heart-{effect_id}" '
            f'style="left: {left_pos}%; animation-delay: {delay}s; font-size: {size}rem;">'
            f"{emoji}</div>"
        )

    # CSS 애니메이션으로 하트가 위로 올라가며 자연스럽게 사라지게 합니다.
    # pointer-events: none 덕분에 하트가 떠다니는 동안에도 버튼을 계속 누를 수 있습니다.
    st.markdown(
        f"""
        <style>
        @keyframes floatUp_{effect_id} {{
            0% {{
                transform: translateY(0) scale(0.8);
                opacity: 1;
            }}
            100% {{
                transform: translateY(-85vh) scale(1.4);
                opacity: 0;
            }}
        }}
        .heart-container-{effect_id} {{
            position: fixed;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 9999;
            overflow: hidden;
        }}
        .floating-heart-{effect_id} {{
            position: fixed;
            bottom: -30px;
            animation: floatUp_{effect_id} 1.8s ease-out forwards;
        }}
        </style>
        <div class="heart-container-{effect_id}">
            {hearts_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


# 8. 메뉴 그림, 메뉴 이름, 하트 버튼을 한 줄씩 화면에 출력합니다.
for menu, image_url in MENU_ITEMS.items():
    # 화면을 왼쪽(그림), 가운데(메뉴 이름), 오른쪽(하트 버튼) 3칸으로 나눕니다.
    col_img, col_name, col_btn = st.columns([1, 3, 1.2], vertical_alignment="center")

    with col_img:
        # 메뉴 그림을 보여 줍니다. (width 숫자를 바꾸면 그림 크기를 조절할 수 있습니다.)
        st.image(image_url, width=80)

    with col_name:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.markdown(f"#### {menu}")

    with col_btn:
        # 현재 메뉴의 하트 수를 가져옵니다.
        heart_count = st.session_state.hearts[menu]

        # 하트 버튼 생성
        st.button(
            label=f"❤️ {heart_count}",
            key=f"heart_btn_{menu}",
            on_click=add_heart,
            args=(menu,),
            use_container_width=True,
        )

# 9. 하단에 전체 하트 합계를 표시합니다.
st.divider()
total_hearts = sum(st.session_state.hearts.values())
st.info(f"오늘 급식에 모인 총 하트 수: ❤️ {total_hearts}개")

# 10. 방금 하트 버튼을 눌렀다면 하트 효과를 실행하고 상태를 다시 꺼 둡니다.
if st.session_state.show_effect:
    show_heart_effect(st.session_state.last_liked_menu, st.session_state.effect_id)
    st.session_state.show_effect = False
