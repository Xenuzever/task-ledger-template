<!-- This file is auto-generated from README.md. Do not edit directly. -->

[English](README.md)

# task-ledger-template

![Method: AI-Driven](https://img.shields.io/badge/Method-AI--Driven-blue)
![Platform: GitHub Projects](https://img.shields.io/badge/Platform-GitHub%20Projects-24292f)
![Patrol: 30 min](https://img.shields.io/badge/Patrol-30%20min-green)
![Dispatch: Agent-Agnostic](https://img.shields.io/badge/Dispatch-Agent--Agnostic-orange)
![Network: Muse Network](https://img.shields.io/badge/Network-Muse%20Network-purple)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow)
![Last Commit](https://img.shields.io/github/last-commit/Xenuzever/task-ledger-template)

AI 駆動タスク進行のための公開テンプレート。

AI エージェントが定期巡回でタスクを前進させ、人間は判断と確認に集中する。司令塔エージェント（例：Muse）が一覧を管理し、作業エージェント（Claude Code / Codex など）はエージェント非依存の指示書形式で並列にディスパッチできる。

## すぐ分かる要点 — これ、使える？

| | |
|---|---|
| これは何か | AI エージェントにタスクを進めさせるための方式＋テンプレート。GitHub 上の巡回チェック付き一覧、物事ごとのプロジェクト、証拠ベースの完了判定 |
| 必要なもの | GitHub アカウント、`gh` CLI（`project` スコープ）、司令塔になる AI エージェント（例：Muse）。作業エージェント（Claude Code、Codex など）は任意 |
| 費用 | 無料。GitHub の無料枠と、無料・オフラインの道具だけで構築 |
| ライセンス | MIT |
| 状態 | テンプレート v0.1 — 作者が実運用しながら公開で改善中 |

## アーキテクチャ（C4 モデル、図は英語）

### Level 1 — System Context

![C4 System Context](docs/images/c4-context.png)

### Level 2 — Containers

![C4 Containers](docs/images/c4-container.png)

## なぜこの方式か

- **タスクが漏れない。** すべてのタスクが一覧にあり、巡回が総なめする。チャットの中にしかないタスクがなくなる。
- **「状況は？」と聞かなくて済む。** 入り口は1つで、すべての物事とその進み具合が一覧で見える。
- **人間は判断だけに集中できる。** それ以外はエージェントが前進させ、判断が要るものだけを Yes/No 形式＋推奨で上げる。
- **二重管理にならない。** 事実は1か所だけ。一覧は「何を確認するか」、プロジェクトは「どこまで進んだか」。
- **完了は検証済みという意味になる。** 完了は自己申告ではなく証拠（コミット、テスト結果、本番確認）で判定する。
- **エージェントが替わっても続く。** 構成は GitHub 上にあり、特定のエージェントの記憶の中にない。別のエージェントや人への引き継ぎができる。
- **無料枠で回る。** GitHub と無料のオフラインの道具だけで、新しい有料サービスは要らない。

## 構成

| ファイル | 内容 |
|---|---|
| `DESIGN.md` | 方式の全体像：全体像、役割分担、リポジトリ有無のパターン、状態遷移、運用ルール、置き場所の決め方、他者のエージェントとの連携（Muse Network） |
| `templates/task-ledger.md` | タスク一覧のテンプレート（種別・周期・並列グループ・状態・次の一手・詳細リンク） |
| `skill/SKILL.md` | この構成を GitHub 上に構築するスキル（手順、ディスパッチ形式、アダプタ、並列の決め） |
| `AGENTS.md` | このリポジトリで作業するエージェントの入口と決め |
| `LICENSE` | MIT License |

## 使い方

1. `DESIGN.md` を読み、方式を理解する。
2. `skill/SKILL.md` をエージェントに読ませ、自分のアカウント／組織に構成を構築させる。
3. 運用は「一覧リポジトリを巡回が読み、物事ごとのプロジェクトに進捗を反映する」形で行う。

## 原則

- 一覧＝「何を確認するか」、プロジェクト＝「どこまで進んだか」。同じ事実を二か所に書かない。
- 状態は 未着手／進行中／確認待ち／完了 の4つだけ。
- 完了は自己申告ではなく証拠（コミット、テスト結果、本番確認）で判定する。
- 取り返しのつかない操作は、人間の確認なしに行わない。
