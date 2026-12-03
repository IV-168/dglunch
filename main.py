# streamlit 라이브러리를 st라는 이름으로 불러옵니다.
import streamlit as st

# 1. 웹 페이지의 기본 설정(브라우저 탭 제목과 아이콘)을 지정합니다.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",
)

# 2. 앱 상단에 제목과 날짜 안내를 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.caption("좋아하는 메뉴 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 보기 좋게 구분선을 그립니다.

# 3. 오늘의 급식 메뉴 이름과 그림 주소를 딕셔너리(사전) 형태로 묶어서 저장합니다.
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

# 4. 각 메뉴의 하트 수를 기억할 공간(session_state)을 초기화합니다.
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 숫자가 0으로 초기화되지 않도록 st.session_state에 저장해 둡니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in MENU_ITEMS}


# 5. 버튼을 눌렀을 때 해당 메뉴의 하트 수를 1 올려주는 함수입니다.
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


# 6. 메뉴 그림, 메뉴 이름, 하트 버튼을 한 줄씩 화면에 출력합니다.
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

        # 하트 버튼 생성:
        # - 버튼 글자에 현재 하트 수가 함께 표시됩니다.
        # - key는 각 버튼을 구분하기 위한 고유 이름입니다.
        # - on_click으로 버튼을 누르면 add_heart 함수가 실행되도록 연결합니다.
        st.button(
            label=f"❤️ {heart_count}",
            key=f"heart_btn_{menu}",
            on_click=add_heart,
            args=(menu,),
            use_container_width=True,
        )

# 7. 하단에 전체 하트 합계를 표시합니다.
st.divider()
total_hearts = sum(st.session_state.hearts.values())
st.info(f"오늘 급식에 모인 총 하트 수: ❤️ {total_hearts}개")
