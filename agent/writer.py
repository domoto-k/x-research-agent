"""投稿文を生成するモジュール"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from rich.console import Console

from agent.llm import chat

console = Console()
PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


class Writer:
    def __init__(self, config: dict[str, Any]):
        self.config = config
        self.genre = config.get("genre", "AIエージェント")
        self.tone = config.get("tone", "opinionated")
        self.posting_cfg = config.get("posting", {})
        self.max_length = self.posting_cfg.get("max_length", 280)

    def write(self, summary: str) -> str:
        prompt_template = (PROMPTS_DIR / "write_post.txt").read_text(encoding="utf-8")
        system = (
            prompt_template
            .replace("{{genre}}", self.genre)
            .replace("{{max_length}}", str(self.max_length))
        )

        user_content = f"リサーチ結果のまとめ:\n\n{summary}\n\n上記をもとに、意見強めの投稿文を1つ作成してください。"

        console.print("[cyan]✍️  投稿文を生成中...[/cyan]")
        post = chat(system=system, user=user_content, temperature=0.8)

        # ハッシュタグ追加（設定されている場合）
        if self.posting_cfg.get("add_hashtags"):
            hashtags = self.posting_cfg.get("hashtags", [])
            if hashtags and not any(h in post for h in hashtags):
                post = post.rstrip() + "\n\n" + " ".join(hashtags[:2])

        console.print("[green]✓ 投稿文生成完了[/green]")
        return post.strip()
