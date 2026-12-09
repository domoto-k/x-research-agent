# X Research & Auto-Post Agent

全世界のX（Twitter）から指定ジャンルをリサーチし、まとめ・投稿文作成・投稿までを行うエージェントです。

## 特徴

- **ジャンル指定**：初回にジャンルを設定
- **リサーチ**：Xのセマンティック検索 + キーワード検索を組み合わせ
- **まとめ & 投稿文生成**：Grok（xAI API）で高品質な投稿文を作成
- **投稿**：デフォルトは**承認制**（安全）。完全自動も選択可能
- **定期実行対応**：cron や GitHub Actions などで回せる設計

## 重要なお知らせ（必ず読んでください）

- **完全自動投稿はアカウント凍結リスクがあります**。最初は必ず「承認制」で運用してください。
- X APIは有料です。Developer Portalでアプリを作成し、課金プランを確認してください。
- 他者の投稿をそのまま転載しないでください。引用・要約・自分の視点を加える運用を推奨します。
- 本リポジトリは教育・個人利用目的のスターターです。本番運用時は自身の責任で利用してください。

## 必要環境

- Python 3.10+
- xAI API Key（Grok）
- X (Twitter) API credentials（Bearer Token + OAuth 1.0a または OAuth 2.0）

## セットアップ

```bash
# 1. クローン
git clone https://github.com/YOUR_USERNAME/x-research-agent.git
cd x-research-agent

# 2. 仮想環境
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. 依存関係
pip install -r requirements.txt

# 4. 環境変数
cp .env.example .env
# .env を編集してキーを入れる

# 5. 設定
cp config.example.yaml config.yaml
# config.yaml でジャンルや投稿スタイルを設定
```

## 使い方

### 1. ジャンルを設定して1回実行（推奨）

```bash
python main.py --genre "AIエージェント開発" --mode draft
```

- `draft` モード：リサーチ → まとめ → 投稿文を作成し、`data/drafts/` に保存。投稿はしません。
- 内容を確認後、気に入ったものを手動で投稿するか、後述の承認フローを使います。

### 2. 承認制で投稿

```bash
python main.py --mode approve
```

最新の下書きを表示し、`y` を入力すると投稿します。

### 3. 完全自動（非推奨・自己責任）

```bash
python main.py --genre "AIエージェント開発" --mode auto
```

### 4. 定期実行例（cron）

```cron
0 8 * * * cd /path/to/x-research-agent && .venv/bin/python main.py --mode draft
```

## 設定ファイル（config.yaml）

```yaml
genre: "AIエージェント開発"
language: "ja"                    # 投稿言語
tone: "informative"               # informative / casual / opinionated
max_posts_per_run: 1
research:
  hours_back: 24
  min_likes: 20
  max_results: 30
posting:
  mode: "draft"                   # draft | approve | auto
  include_sources: true
  max_length: 280
```

## プロジェクト構成

```
x-research-agent/
├── main.py                 # エントリーポイント
├── config.example.yaml
├── .env.example
├── requirements.txt
├── agent/
│   ├── researcher.py       # Xリサーチ
│   ├── summarizer.py       # まとめ
│   ├── writer.py           # 投稿文生成
│   └── poster.py           # 投稿処理
├── prompts/
│   ├── research.txt
│   ├── summarize.txt
│   └── write_post.txt
└── data/
    ├── drafts/             # 下書き保存先
    └── history/            # 実行履歴
```

## 注意事項・ベストプラクティス

1. 最初の1〜2週間は必ず `draft` または `approve` モードで運用する
2. 同じ内容の連投を避ける（履歴管理あり）
3. 引用する場合は出典を明記する
4. 投稿頻度は1日1〜3回程度に抑える
5. Xの自動化ポリシーを定期的に確認する

## ライセンス

MIT

## 免責

本ツールの利用により発生したアカウント制限・凍結・その他の損害について、作者は一切の責任を負いません。
