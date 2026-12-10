
"""CareerMate AI - 취업 준비 할 일 관리 MCP 서버"""

import json
from datetime import datetime
from pathlib import Path
from fastmcp import FastMCP

TASKS = Path(__file__).with_name("tasks.json")

mcp = FastMCP("careermate-tasks")


def _load() -> list[dict]:
    if not TASKS.exists():
        return []
    return json.loads(TASKS.read_text(encoding="utf-8"))


def _save(tasks: list[dict]) -> None:
    TASKS.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


@mcp.tool
def list_tasks() -> str:
    """저장된 취업 준비 할 일 목록을 보여 준다."""
    tasks = _load()

    if not tasks:
        return "등록된 취업 준비 할 일이 없습니다."

    return "\n".join(
        f"{t['id']}. {t['text']} (기한: {t['due']}, 등록: {t['at']})"
        for t in tasks
    )


@mcp.tool
def add_task(text: str, due: str = "미정") -> str:
    """취업 준비 할 일을 추가한다. text는 할 일, due는 완료 기한이다."""
    tasks = _load()

    new_id = max((t["id"] for t in tasks), default=0) + 1

    tasks.append({
        "id": new_id,
        "text": text,
        "due": due,
        "at": datetime.now().strftime("%m-%d %H:%M")
    })

    _save(tasks)

    return f"{new_id}번 할 일을 추가했습니다: {text} (기한: {due})"


@mcp.tool
def delete_task(task_id: int) -> str:
    """번호(task_id)로 취업 준비 할 일을 삭제한다."""
    tasks = _load()

    remaining = [t for t in tasks if t["id"] != task_id]

    if len(remaining) == len(tasks):
        return f"{task_id}번 할 일이 없습니다."

    _save(remaining)

    return f"{task_id}번 할 일을 삭제했습니다."


if __name__ == "__main__":
    mcp.run(show_banner=False)

