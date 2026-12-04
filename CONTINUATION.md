---
Project-State-ID: yukkuri-six-channel-reverse-benchmark-v1
State-Revision: 2026-12-04.1
Updated: 2026-12-04 JST
Product-State: six-benchmarks-configured-reproduction-evidence-pending
Product-Gate: six-complete-reference-evidence-sets
Recommended-Next: prepare-b05-authorized-static-evidence-intake
External-State: local-feature-branch
Development-Audio-Policy: static_only_and_silent
Handoff-Branch: codex/yukkuri-six-benchmark-reverse-engineering-v1
Handoff-PR: none
Required-Base: 543b46ee5f9dd1ced48ed48b912c23449652fa3f
---

# CONTINUATION — NLMYTGen

最終確認: 2026-12-04（`docs/runtime-state.md`（110行、2026-08-03）の主張を git・ブランチ・実ファイルと照合して移した。`docs/project-context.md`・`docs/PROJECT_COCKPIT.md` も確かめた）

## 目標と完成条件

NotebookLM 由来の台本から、YMM4 で実際に書き出せるゆっくり解説動画までを再現できる制作パイプライン（Python は接着剤のみ。音声・動画の生成と YMMP のゼロ生成はしない）。
現在の完成条件: 6 本のゆっくり解説チャンネルのベンチマーク（G-28）を、B05 から順に証拠付きで再現し、人間が採否を判定する。
詳細: `docs/project-context.md`、`docs/INVARIANTS.md`、`docs/REPO_LOCAL_RULES.md`。

## 現在地

- ブランチ `codex/yukkuri-six-benchmark-reverse-engineering-v1`、HEAD `68bcb2e`（2026-11-10）、上流と `0 0`、`origin/master` から 53 commit 先で 0 遅れ（2026-12-04 実測）。master へは未統合。
- 実装 commit: G-28 ベンチマーク pack `dc70df0`（2026-08-03）。その後に lane authority review `937daf1`、content production lanes `6bfdf0d`、generated video challenge の checkpoint `a203cf3`・入力 `03d1a29`。
- 6 ターゲット（B01〜B06）はすべて `blocked_by_missing_evidence`。生成した pack は取り込みと gate の契約で、完成した 6 本の動画ではない。直近の候補は B05 `compact_question_overview`（次に B02、B03、B01、B04、B06）。
- 別レーン `DEVELOPMENT_GENERATED_VIDEO_CHALLENGE-20260813-NLMYTGEN-001`（新紙幣の 20〜35 秒の MP4）は、入力は用意済みで、書き出しに使える `YukkuriMovieMaker.exe` が無い（2026-08-13 の記録。2026-12-04 は未再確認）ため止まっている。MP4 も review 候補も無い。
- 主な入口: `python -m src.cli.main build-yukkuri-benchmark-pack --format json`、`python -m pytest tests/test_yukkuri_benchmark_reproduction.py -q`。静的 HTML は自動では開かない。
- 動画・音声: development は無音で、公開プレーヤー・YMM4 の窓・書き出し済み動画は使わない。公開・upload・release・PR・main 統合は行っていない。
- 受理済みで不変: 新紙幣の内部 cut、dependency lock（`uv.lock`・`gui/package-lock.json`）。Electron 35.7.5 のセキュリティ対応（major 互換）は別判断のまま。

## 判断待ち

| ID | 問い | 選択肢 | 選ぶと変わること | 止まっている作業 | Recordinator Q |
|---|---|---|---|---|---|
| D1 | B05 の証拠 intake の入力を、誰が・どの形で用意するか | A: 本人が許可した全文台本・話者対応・タイムライン・字幕と配置の計測・権利確認済みの代替素材・YMM4 で保存したテンプレートを渡す / B: 先に別の B0x を選ぶ / C: 保留 | A で B05 を既存の IR・registry・テンプレート経路へ対応づけ、静的 readback まで進められる。B・C は着手順が変わる | B05 の intake、G-28 の完成 | 未起票 |
| D2 | 次に進める線をどれにするか | A: G-28 ベンチマーク（B05 から） / B: generated video challenge（YMM4 実行体が前提） / C: 2026-07-28 の PROJECT_COCKPIT が示す Electron 43.2.0 互換の隔離監査 | 同時に進める線を 1 本に絞れる。現状は 3 本の「次の一手」が別文書に並んでいる | D1、challenge の再開、Electron 対応 | 未起票 |
| D3 | 許可できる `YukkuriMovieMaker.exe` を用意する・場所を指定するか | 本人がインストール済みの場所を示す / 取得・EULA 同意を本人が行う / 当面しない | 示されれば challenge と B05 の書き出し比較を再開できる。取得・インストール・EULA 同意は本人の操作 | challenge の書き出し、全ターゲットの最終 render 比較 | 未起票 |
| D4 | `docs/PROJECT_COCKPIT.md`（GitHub 上の要約。ヘッダ項目は本書と同期を検査する）と、`docs/project-context.md` 先頭の古い「現在」節をどうするか | A: PROJECT_COCKPIT を廃止して README から本書へ向ける / B: 現状維持（ヘッダ項目だけ本書と同期） | A は状態文書が 1 本になる（`scripts/check_project_state_sync.py` の検査対象を変える）。B は 2 本のまま | 状態文書の完全な 1 本化 | 未起票 |
| D5 | 53 commit 先のこのブランチを master へ統合するか | 統合する / 現状維持 | 統合すると、別 lane の worktree 3 本（先行 6〜32 commit）との整理が必要になる | 統合、worktree の整理 | 未起票 |

## 次の一手

- 本人: D1〜D5 を決める。最優先は D2（線を 1 本に絞る）。
- Claude/Codex: D1 の入力が揃ったら B05 を既存の IR・registry・テンプレート経路へ対応づけ、静的 readback まで進める。終了条件: B05 の readback が通り、`tests/test_yukkuri_benchmark_reproduction.py` が通る。音声・書き出し比較は別の許可が出てから。
- Claude/Codex: D3 が解決したら challenge の抜粋（連続した 6〜10 cue）を確定し、YMM4 で書き出す。

## ブロッカー

- 書き出しに使える YMM4 実行体が無い（2026-08-13 の記録）。解消: D3。
- 証拠の入力（全文台本・計測・権利確認済み素材）が無い。解消: D1。
- 状態の正本が分散している。`docs/PROJECT_COCKPIT.md` の本文（2026-07-28 時点の Electron 43.2.0 監査）と `docs/project-context.md` の先頭（2026-07-28 の handoff を「現在」と記載、4359 行）が古いまま。ヘッダ項目は 2026-12-04 に本書へ揃えた（新しい方を採用）が、本文は直していない。解消: D2・D4。
- `scripts/check_project_state_sync.py` は削除前に失敗していた（runtime-state と PROJECT_COCKPIT の Recommended-Next・External-State が不一致）。2026-12-04 に PROJECT_COCKPIT のヘッダを本書へ揃えて PASS にした。
- 未確認: `docs/ai/STATUS_AND_HANDOFF.md` は状態ではなく handoff の書式規則（Ruleset v20）なので、廃止せず残した。YMM4 実行体の有無（2026-12-04 は未確認）。

## 引き継ぎ

- 基準 commit: `68bcb2e`。この文書は別 worktree で commit した（commit は `git log -1 -- CONTINUATION.md`）。2026-07-12 の episode 002 pilot の凍結 metadata は `docs/runtime-state.md` を名指しのままで、再結び付けはしていない（`docs/verification/episode_002_default_branch_integration_receipt.json` が hash を固定しているため）。
- テスト結果: 付け替えの前後で `pytest tests` の失敗は同じ 43 件（別 worktree で ignored の局所素材が無いため。比較済み）。`scripts/check_project_state_sync.py` は PASS。`docs/runtime-state.md` は削除済み（読込先は本書の front matter とセクション）。
- 作業ツリー: 主 checkout には別作業の未コミット変更（`docs/DEVELOPMENT_GENERATED_VIDEO_CHALLENGE.md` の変更 27 行、`production_pilots/development_generated_video_challenge_001/` の新規）があり、触っていない。
- 上流との一致: 主 checkout の `codex/yukkuri-six-benchmark-reverse-engineering-v1` は上流と `0 0`。
