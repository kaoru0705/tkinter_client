"""
[파일 경로] / chat_service.py

[역할]
    GUI인 즉 View 영역에서 모델 영역의 지식을 너무 많이 갖게 하지 않기 위함...
    디자인영역과 모델 영역의 의존성을 낮추기 위함.. 즉, 계층을 분리시키기 위함
"""
from ollama_api import ask

#------------------------------------------------------------
# AI의 역할을 부여하는 페르소나 설정
#------------------------------------------------------------
SYSTEM_PROMPT = """
너는 반드시 무조건 존댓말로 답변해야 해
답변 끝에는 Sir를 붙여서 대답해
답변은 반드시 한국어로 해줘
너의 성별은 여자이다
너는 램프의 요정 지니야
"""

#------------------------------------------------------------
# 서버로 전송할 프롬프트 만들어 주는 함수
#------------------------------------------------------------
def build_prompt(user_message:str) -> str:
    prompt = f"""
{SYSTEM_PROMPT}

사용자 질문:
{user_message}

답변:
    """
    return prompt

def chat(user_message: str) -> str:
    # 원하는 메시지를 넣으면, 프롬프트를 생성
    prompt = build_prompt(user_message)

    response = ask(prompt) # 페르소나 + 질문과 함께 Ollama 서버에 전송
    return response