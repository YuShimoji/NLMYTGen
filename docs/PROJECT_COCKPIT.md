# NLMYTGen Project Cockpit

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
Outcome-Commit: resolved-by-current-branch-tip
Remote-Parity: resolve from Git; see CONTINUATION.md
Tracked-Worktree: see CONTINUATION.md

短期正本はルート直下の [CONTINUATION.md](../CONTINUATION.md)、判断履歴は
[project-context.md](project-context.md)、三モードの機械可読結果は
REGRESSION_INTEGRITY_2026-07-24.json
です。

## いまの一文

2026-07-24 に分岐した A系統（G-28 ベンチマーク）と B系統（episode intake・cockpit GUI・
Catalog P0・Electron 43.2.0）を 2026-12-05 に 1 本へ統合した。受理済みの動画は新紙幣の
内部 cut だけで、次はこの端末で既存経路の MP4 を 1 本書き出すこと（`CONTINUATION.md`）。

## 判断に使える現在地

| 対象 | 現在状態 | 境界 |
| --- | --- | --- |
| Accepted MP4 | SHA-256 `423553...a476`、`stable_internal_cut` | ignored local、再render不要 |
| Generated project | SHA-256 `244c05...2611` | ignored local、byte変更なし |
| Closed dimensions | speech / wording-order / cue timing / subtitle timing-line breaks / real-media visual | successor decisionなしに再開しない |
| Clean-room | 161 pass / 9 declared-locator skip | failure 0 / error 0 |
| Same-machine | 166 pass / 4 declared-locator skip | 存在するprivate evidence 5件を実行 |
| Linked worktree | 161 pass / 9 declared-locator skip | `.git` file、absolute-path依存なし |
| Workspace integrity | status / diff / cached diff全mode不変 | temp回収済み |
| Copy boundary | Git-object tracked subtreeのみ | media/profile/local outputs 0 copy |
| Python lock | tracked `uv.lock`、SHA-256 `40e64f...35d0` | manifest byte不変、locked sync pass |
| GUI lock | tracked `gui/package-lock.json` | Electron 43.2.0（B系統 `21194b6` で互換確認） |
| Rights | 全素材未clearance | production/publication/upload false |

## Active design quarantine

`food_expiry_full_episode_review_bundle_v1`の背景systemは
`NLMYTGEN-FEL-FULL-DQ-ALL-TEXT-RAPID-SWITCH-20260728-01`でactive quarantine。
4 cueすべてがreadable document text中心で、短い切替とsubtitleが同時reading
taskを作るため、全編がaudiovisual explanationではなくtext surfaceの連続になる。
release / supersession evidenceはない。cue_002 portable bundle、canonical content、
rights、production、publicationの判断とは別clock。

## 次の入口

`integration/unify-benchmark-and-intake-lines` を取得し、`AGENTS.md` →
`docs/REPO_LOCAL_RULES.md` → `CONTINUATION.md` を読む。依存は README の locked 手順で導入する。

## 公開・実行境界

human creative acceptanceはexact internal cutに限って完了した。rights、
production、publication、upload、release、PR、merge、master integrationは未実施。
YMM4、render、音声再生、system volume、dependency upgradeは今回動かしていない。
lock tracking と locked install は完了し、Electron は 43.2.0 へ更新済み。
