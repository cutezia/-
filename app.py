

GitHub에 올려서 Streamlit Community Cloud로 배포할 챗봇을 만들어줘.
주제는 연애상담이야. (다른 주제로도 바꿔도 됨)
모델은 gemini-2.5-flash-lite 사용
API 키는 secrets로 불러오기
채팅 기록 유지, 오류 처리 포함
app.py랑 requirements.txt 내용 알려줘
Secrets에 넣을 키 형식도 알려줘

빠른 답변
좋아. Streamlit Community Cloud에 바로 올릴 수 있는 연애상담 챗봇 예제를 만들어줄게.

기능:

Gemini 2.5 Flash Lite 사용

API Key는 Streamlit Secrets 사용

채팅 기록 유지 (st.session_state)

오류 처리 포함

ChatGPT 스타일 UI

GitHub 업로드 후 바로 배포 가능

app.py
import streamlit as st
from google import genai

# 페이지 설정
st.set_page_config(
    page_title="연애상담 챗봇",
    page_icon="💖",
)

st.title("💖 연애상담 챗봇")
st.caption("Gemini 2.5 Flash Lite 기반")

# API Key 불러오기
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("Secrets에 GEMINI_API_KEY를 설정해주세요.")
    st.stop()

# Gemini 클라이언트
client = genai.Client(api_key=api_key)

# 채팅 기록 저장
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "안녕하세요 😊\n"
                "연애 고민, 썸, 이별, 재회, 고백 등 무엇이든 편하게 이야기해주세요."
            ),
        }
    ]

# 이전 대화 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 사용자 입력
if prompt := st.chat_input("연애 고민을 입력하세요..."):

    # 사용자 메시지 저장
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # AI 응답
    with st.chat_message("assistant"):
        try:
            with st.spinner("생각 중..."):

                # 대화 기록 구성
                history_text = ""

                for msg in st.session_state.messages:
                    role = "사용자" if msg["role"] == "user" else "상담사"
                    history_text += f"{role}: {msg['content']}\n"

                system_prompt = """
당신은 따뜻하고 공감 능력이 뛰어난 연애 상담사입니다.

규칙:
- 상대방을 비난하지 말 것
- 현실적인 조언 제공
- 공감 → 분석 → 조언 순서로 답변
- 한국어로 답변
- 너무 단정적으로 판단하지 말 것
"""

                response = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=f"""
{system_prompt}

다음은 지금까지의 대화입니다.

{history_text}

상담사 답변:
"""
                )

                answer = response.text

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                    }
                )

        except Exception as e:
            error_msg = f"오류가 발생했습니다.\n\n{str(e)}"

            st.error(error_msg)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": error_msg,
                }
            )
requirements.txt
streamlit
google-genai
Streamlit Secrets 설정
Streamlit Cloud → App → Settings → Secrets

다음처럼 입력

GEMINI_API_KEY = "여기에_본인_API키"
예시

GEMINI_API_KEY = "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXX"
GitHub 구조
love-chatbot/
│
├── app.py
├── requirements.txt
└── .gitignore
.gitignore

.env
.secrets
__pycache__/
배포 방법
GitHub에 업로드

Streamlit Community Cloud 접속

New App

GitHub Repository 선택

Main file path

app.py
Deploy

Secrets에 API Key 입력

재배포

추가로 원하면:

대화 저장/불러오기

연애 유형 테스트 기능

MBTI 기반 상담

음성 입력(STT)

답변 스트리밍 출력

예쁜 카카오톡 스타일 UI

까지 넣은 완성형 버전(app.py 100줄 내외)도 만들어줄 수 있어.


