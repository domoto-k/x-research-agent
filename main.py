#!/usr/bin/env python3
"""
X Research & Auto-Post Agent
ジャンルを指定してXをリサーチ → まとめ → 投稿文作成 → 投稿
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from agent.researcher import Researcher
from agent.summarizer import Summarizer
from agent.writer import Writer
from agent.poster import Poster

console = Console()
ROOT = Path(__file__).parent


def load_config(path: Path) -> dict:
    if not path.exists():
        console.print(f"[red]設定ファイルが見つかりません: {path}[/red]")
        console.print("config.example.yaml をコピーして config.yaml を作成してください。")
        sys.exit(1)
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> None:
    parser = argparse.ArgumentParser(description="X Research & Auto-Post Agent")
    parser.add_argument("--genre", type=str, help="上書き用ジャンル")
    parser.add_argument(
        "--mode",
        type=str,
        choices=["draft", "approve", "auto"],
        help="動作モード (draft=下書きのみ / approve=承認制 / auto=完全自動)",
    )
    parser.add_argument("--config", type=str, default="config.yaml", help="設定ファイルパス")
    args = parser.parse_args()

    load_dotenv()
    config = load_config(ROOT / args.config)

    # CLI引数で上書き
    if args.genre:
        config["genre"] = args.genre
    if args.mode:
        config.setdefault("posting", {})["mode"] = args.mode

    genre = config.get("genre", "AIエージェント")
    mode = config.get("posting", {}).get("mode", "draft")
    tone = config.get("tone", "opinionated")

    console.print(
        Panel(
            f"[bold]ジャンル[/bold]: {genre}\n"
            f"[bold]トーン[/bold]: {tone}\n"
            f"[bold]モード[/bold]: {mode}",
            title="X Research Agent",
            border_style="blue",
        )
    )

    if mode == "auto":
        console.print(
            "[bold red]⚠️  完全自動モードです。アカウント凍結リスクがあります。[/bold red]\n"
            "最初のうちは --mode draft または --mode approve を強く推奨します。\n"
        )

    # 1. リサーチ
    researcher = Researcher(config)
    posts = researcher.search()
    if not posts:
        console.print("[yellow]リサーチ結果が空のため終了します。[/yellow]")
        return

    # 2. まとめ
    summarizer = Summarizer(config)
    summary = summarizer.summarize(posts)
    console.print(Panel(summary, title="まとめ", border_style="green"))

    # 3. 投稿文作成
    writer = Writer(config)
    post_text = writer.write(summary)

    # 4. 投稿処理
    poster = Poster(config)
    poster.run_with_mode(post_text, summary, posts, mode)


if __name__ == "__main__":
    main()
