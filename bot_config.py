
"""CareerMate AI - 취업 준비 도우미 봇 설정"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent

# 인덱스 설정
INDEX = os.getenv("BOT_INDEX", "index_my")
INDEX_DIR = (HERE / INDEX).resolve()

# 기능 설정
USE_RAG = True
USE_MCP = True

# 봇 기본 정보
BOT_INTRO = "CareerMate AI - AI 취업 준비 도우미"
TOPIC = "취업준비"
TOPIC_DESC = "채용공고, 기업 채용 정보, 이력서, 자기소개서, 지원 자격 및 면접 준비 자료를 찾아봐야 답할 수 있는 질문"

TOPIC_EXAMPLES = [
    "이 채용공고의 주요 자격 요건을 정리해 줘",
    "김민준 이력서와 이 채용공고가 얼마나 잘 맞아?",
    "박서연 자기소개서를 바탕으로 면접 질문을 만들어 줘",
]

DOC_NAME = "취업 준비 자료"
REWRITE_HINT = "취업 관련 용어(채용공고·지원자격·직무역량·이력서·자기소개서·면접 등)"
REWRITE_EXAMPLE = "'여기 지원하려면 뭐가 필요해?' → '해당 채용공고의 지원 자격과 우대 사항은 무엇인가요?'"
CITE_EXAMPLE = "채용공고 PDF p.3"
TOPIC_HELP = "채용공고·이력서·자기소개서·면접 관련 질문에 취업 준비 자료를 검색해 근거와 함께 답합니다"

DEMO = [
    ("thread-A", "지마켓 Backend Engineer 채용의 주요 자격 요건을 정리해 줘"),
    ("thread-A", "그중에서 가장 중요하게 보는 기술 역량은 뭐야?"),
    ("thread-B", "김민준 이력서를 요약해 줘"),
    ("thread-C", "박서연 자기소개서의 보완할 점을 알려줘"),
    ("thread-D", "내 취업 준비 할 일 보여줘"),
    ("thread-D", "SQLD 공부 계획을 할 일로 추가해 줘"),
]

def source_label(doc) -> str:
    m = doc.metadata
    head = m.get("article") or m.get("title") or m.get("chapter") or ""
    where = m.get("source", "?")
    if "page" in m:
        where += f" p.{m['page']}"
    if "row" in m:
        where += f" 행{m['row']}"
    return f"{head} · {where}" if head else where

