# Nuvio HTPC Brasil - checkpoint ML03 draft (2026-11-27)

Scope: language-only fork of UmbraProjects/NuvioDesktop. Keep original name, GPL-3.0, UI, player, profiles, application ID and features. No other projects touched.
Fork: https://github.com/danilopagotto82/NuvioHTPC-Brasil
Checkout: D:\NuvioHTPC-Brasil
Branch: pt-br/v1.17.0
HTPC base: 37b537559ae3c291c9186d203ca63159a7483912
Previous validated structural seed: 248e4fee3cb65b5c8315fa07c6415b7865950040
PT-BR reference: NuvioMedia/NuvioDesktop 1ece6d7ae5dbda29d0ab05952375692a56d81078.

## Status
ML01 fork/clone PASS; ML02 seed PASS (1775 reused).
ML03 preliminary resource coverage 5722/5722, zero missing/extra/format-shape mismatches; validated twice. 1775 seed entries preserved, 3106 adapted PT-PT, 199 manual drafts, 308 same-English-text translation memory, 334 same-as-English from PT-PT. All new candidates need linguistic review; existing seed also needs contextual smoke test. Coverage is not language approval. Original locale directories unchanged. Portuguese (Brazil) selectable, not default. Build and runtime NOT_RUN.
ML04 structural CI workflow prepared in local/ml03-with-ci commit 23ba3e0; push rejected because GitHub OAuth lacks workflow scope. Workflow is not on this published branch. Installer, release, visual approval, CI and automatic synchronization NOT_RUN. To publish workflow after explicit authorization, use GitHub credentials with workflow scope and add just the reviewed workflow from the preserved local branch.

## Next exact action
Review docs-ptbr/review-queue-ml03.csv by feature against English and actual code contexts; prioritize untranslated-looking entries (334), changed source meaning, player, appearance, navigation, library, onboarding, errors, settings, then descriptions. Preserve tokens/markup/newlines; do not blindly translate technical brands or protocol identifiers. Rules in ptbr_draft_ml03.py were preliminary, not final Portuguese. Do not rerun seed/draft against this edited locale. Record review results per key in CSV; correct actual XML as needed. Use Gemini/Antigravity with available user login for bulk contextual language review (no paid API or install without permission); ChatGPT for final terminology and focused review; Codex only if needed for difficult integration/build. No automated translation service or external secret used so far.
After review run python scripts/ptbr_validate.py; check visible Kotlin hardcoded strings separately. Perform consolidated Gradle Windows build as documented upstream; verify language selection, fallback, core screens and layout; do not install over an existing app or publish release before smoke.

## Upstream incremental procedure
Read latest release with gh api repos/UmbraProjects/NuvioDesktop/releases/latest --jq .tag_name. Fetch the verified tag from upstream (not origin) and compare its English resources against 37b537559ae3c291c9186d203ca63159a7483912 with git diff --name-status and per-key comparison. Create isolated next-version branch from the verified upstream release; carry PT-BR changes only, preserve exact matches, put added/changed keys in review. Review any AppLanguage.kt conflicts, then run structural validator and one build/smoke. Never automatically overwrite a reviewed translation or publish a release without the gates. Scheduled sync is not active; fork default branch stays untouched.
