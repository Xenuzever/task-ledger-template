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
