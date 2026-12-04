---
Project-State-ID: nlmytgen-unified-restart-v1
State-Revision: 2026-12-05.1
Updated: 2026-12-05 JST
Product-State: two-lines-unified-no-new-video-since-accepted-cut
Product-Gate: one-mp4-rendered-on-this-terminal
Recommended-Next: locate-ymm4-and-render-one-existing-route-mp4
External-State: integration-branch-pushed-master-not-updated
Development-Audio-Policy: static_only_and_silent
Handoff-Branch: integration/unify-benchmark-and-intake-lines
Handoff-PR: none
Required-Base: c9c5f4b
---

# CONTINUATION — NLMYTGen

最終確認: 2026-12-05（再始動。2026-07-24 `c9c5f4b` で分岐した A系統・B系統と、未統合の slim・continuation を 1 本に統合した）

## 目標と完成条件

NotebookLM 由来の台本から、YMM4 で実際に書き出せるゆっくり解説動画までを GUI で再現できる制作パイプライン（Python は接着剤のみ。音声・動画の生成と YMMP のゼロ生成はしない）。
完成条件: NotebookLM の新しい台本から GUI だけで作った MP4 を本人が採用する。完了は動画で判定し、gate・記録・テスト件数では判定しない。
詳細: `docs/project-context.md`（判断履歴）、`docs/INVARIANTS.md`、`docs/REPO_LOCAL_RULES.md`。

## 現在地

- ブランチ `integration/unify-benchmark-and-intake-lines`（A系統 `68bcb2e` + slim `b81cb86` + continuation `a86edd8` + B系統 `0cc982f`）。master は 2026-07-13 `37a02fb` のまま。
- 受理済みの動画は 2026-07-24 の新紙幣の内部 cut だけ。その後の B系統の書き出し（history 420 秒、29.6 秒の証明）は本人が不採用にし、生成 SVG を素材に使う方法は禁止（`docs/project-context.md` 2026-08-09）。
- A系統の成果: G-28 の 6 チャンネル・ベンチマーク pack（`build-yukkuri-benchmark-pack`）。B01〜B06 はすべて証拠不足で、再現済みは 0。
- B系統の成果: episode intake・current-basis gate・cockpit GUI、factory queue、Catalog P0 の読み取り専用検証器（`scripts/validate_catalog.py`）、Electron 43.2.0（`gui/package-lock.json`）。
- 新紙幣 6 cue の challenge 入力は作業出力として `D:\AI-Runs\NLMYTGen\development_generated_video_challenge_001\` に置いた（`NLMYTGEN_REPO_ROOT` を指定して `verify_package.py`）。素材 6 件が無く failed。
- 通常入口: GUI は `start-gui.bat`。開発確認は `python scripts/check_project_state_sync.py` と対象の focused test。

## 判断待ち

| ID | 問い | 選択肢 | 選ぶと変わること | 止まっている作業 | Recordinator Q |
|---|---|---|---|---|---|
| D3 | この端末の `YukkuriMovieMaker.exe` の場所と、書き出し（無音で確認）の許可 | 場所を示して許可する / 入手と EULA 同意を本人が行う / 当面しない | 示されれば段階 1（既存経路で MP4 を 1 本）へ進める | 段階 1〜3 | 未起票 |
| D6 | 短尺 challenge の尺の条件 | 47.25 秒を許容 / YMM4 側の話速 140% / cue を減らす（台本の変更） | challenge の完了条件が決まる | 段階 2 | 未起票 |
| D7 | 新作で視聴者が得るもの（B系統の問い）と題材 | 一つのテーマの説明 / 時系列の整理 / 比較して判断する検証 | 新作の構成と台本の要件が決まる | 段階 3 | 未起票 |
| D5 | 統合ブランチを master へ入れる方法 | 本人が GitHub で統合する / main への直接 push を許可する / 当面ブランチのまま | `repository-workflow.yaml` は main への直接 push と PR 作成を無効にしているため、担当は実行できない | master の更新 | 未起票 |
| D4 | `docs/PROJECT_COCKPIT.md` を廃止するか | 廃止して README から本書へ向ける / ヘッダだけ本書と同期して残す（現状） | 廃止は約 20 か所の参照（`check_project_state_sync.py`・`dashboard_readiness_ingest.py`・テスト）の変更を伴う | 状態文書の完全な 1 本化 | 未起票 |

## 次の一手

- 本人: D3 を答える（最優先）。D6・D7 は段階 2・3 の着手時でよい。
- Claude: D3 の回答後、`samples/palette.ymmp` と既存の CSV → 台本読込 → `patch-ymmp` → 書き出しで MP4 を 1 本作る。終了条件: MP4 が存在し、ffprobe とフレームの読み出しが通る（音は出さない）。
- Claude: 段階 2 で challenge の素材 6 件を権利の確認できる経路で揃え、6 cue の MP4 を作って本人の採否へ出す。段階 4（G-28 の B05 実測）は段階 3 の不採用理由に関係する項目だけに絞る。

## ブロッカー

- 書き出しに使える YMM4 実行体がこの端末で見つからない（標準の場所に無く、`%LOCALAPPDATA%\YukkuriMovieMaker\v4\temp` に 2026-03-27 の痕跡だけ）。解消: D3。
- challenge の素材 6 件の実ファイルと権利判断が無い（`verify_package.py` で `VISUAL_ASSET_MISSING` 6 件）。B系統の記録では D ドライブの作業機の `workstation-video-storage` ブランチに局所素材があるが、この端末には無い。解消: 段階 2 で素材の入手経路を決める。
- pytest の既知失敗はこの端末に無い局所素材・期待 hash に由来する（下記）。修復は Integrity / Triage の別作業。

## 引き継ぎ

- 統合 commit: challenge の場所 `5d92939`、slim `e09c536`、continuation `ad158d8`、B系統 `3e882d7`。HEAD は `git log -1`。
- テスト結果（2026-12-05、この端末）: `pytest tests` は 1,339 件中 39 件失敗・エラー 0。39 件はすべて B系統単体でも同じく失敗する（portable review bundle 9、cue review packet 11、factory 系 15、catalog・benchmark families・history carrier 各 1、`gui/package.json` の期待 hash 1）。原因はこの端末に無い局所素材（`*.local.ymmp`・書き出し済み素材）と、基準 hash の期待値。全体実行は slim で削除した検証記録 40 件を作り直すため、実行後に消す。`scripts/check_project_state_sync.py` は PASS。
- 上流との一致: `origin/integration/unify-benchmark-and-intake-lines` と `0 0`（push 後に確認）。
- worktree: 統合済みの `D:\wt\nlm`（slim）と `NLMYTGen-regression-integrity-v1` を外した（ignore 済みのローカルファイルは `D:\AI-Runs\NLMYTGen\removed\20261205\` に保存）。残る 2 つ（`NLMYTGen-baseball-sidequest`、`NLMYTGen-common-foundation-audit`）は未統合の別レーンなので残す。
- 統合元ブランチ（`codex/yukkuri-six-benchmark-reverse-engineering-v1`・`codex/nlmytgen-portable-review-bundle-v1`・`slim/nlmytgen-product-focus`・`docs/continuation-*`）は origin に残っている。
