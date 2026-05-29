import streamlit as st
st.set_page_config(page_title="연애 코칭 앱", page_icon="💌")

# 제목
st.title("💌 연애 코칭 앱")
st.write("간단한 고민을 입력하면 연애 코칭 답변을 해주는 웹앱입니다.")

# 사용자 입력
user_input = st.text_area("연애 고민을 입력하세요")

# 버튼 클릭 시 실행
if st.button("코칭 받기"):

    # 입력이 없을 때
    if user_input.strip() == "":
        st.warning("연애 고민을 입력해주세요!")

    # 간단한 조건별 답변
    else:
        st.subheader("💡 연애 코칭 결과")

        # 키워드 기반 간단 코칭
        if "고백" in user_input:
            st.success("진심을 담아 솔직하게 표현해보세요. 자신감 있는 태도가 중요합니다!")

        elif "헤어" in user_input or "이별" in user_input:
            st.success("힘든 시간일 수 있어요. 자신을 먼저 돌보며 천천히 회복하는 것이 중요합니다.")

        elif "짝사랑" in user_input:
            st.success("상대와 자연스럽게 대화할 기회를 늘려보세요. 작은 관심 표현이 도움이 됩니다.")

        elif "싸움" in user_input:
            st.success("감정보다 상황을 차분하게 설명하며 대화하는 것이 좋아요.")

        else:
            st.success("상대방의 마음을 존중하면서 솔직하게 대화해보세요 😊")

# 하단 안내
st.markdown("---")
st.caption("Made with Streamlit 💖")
