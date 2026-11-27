# Nuvio HTPC Brasil - checkpoint ML03 refinement / ML04 (2026-11-27)

Project: language-only fork of UmbraProjects/NuvioDesktop. Original app identity, GPL-3.0, UI, player, runtime behavior and user data must remain unchanged.
Repo: https://github.com/danilopagotto82/NuvioHTPC-Brasil
Checkout: D:\NuvioHTPC-Brasil, branch pt-br/v1.17.0.
Upstream: v1.17.0, 37b537559ae3c291c9186d203ca63159a7483912.
Previous remote checkpoint: c912860718a95280c3f64567bc686378b8f3fb4d.
Translation seed reference: NuvioMedia/NuvioDesktop 1ece6d7ae5dbda29d0ab05952375692a56d81078.

## Verified results
- ML01 fork/clone PASS; ML02 coverage PASS, 5722/5722, no missing or extra resources.
- ML03 preliminary draft: 117 targeted corrections, 344 terminology adjustments, 92 context/grammar corrections, 4 syntax fixes (overlap across passes). Enhanced validator checks resource shape, printf tokens, named tokens, escaped whitespace, URLs. 10 Python tests PASS. Full linguistic approval and hardcoded user-facing string audit PENDING; use review-queue-ml03.csv and the three audit JSON files. No claim of complete translation quality. PT-BR selectable, not default.
- ML04 incremental scripts: ptbr_upstream_diff.py verified original English resources unchanged (5722); ptbr_check_upstream.py queried latest stable release, UP_TO_DATE v1.17.0. No automatic merge/release. Workflow from previous attempt local/ml03-with-ci @ 23ba3e0; CLI token lacks workflow scope. Remote workflow not yet confirmed. Default branch preserved.
- ML05 first Kotlin compilation FAIL (JDK17 vs required JDK21). Portable Eclipse Temurin JDK21 21.0.13.1+2 downloaded under ignored .local-tools, SHA256 bbebea1469996b276683c9299c227b294f85c847039c82633218186a4ad4fbf2 PASS. Second compile started with process-specific JAVA_HOME; log docs-ptbr/compile-jdk21.log, no global Java changes. Gradle converted Compose resources successfully; compile result must be checked. Three Kotlin locale tests added, NOT_RUN. Do not claim build PASS until final exit and verify after last resource changes.
- Official release ZIP downloaded in .local-tools/upstream-v1.17.0; SHA256 04cd691253f22185c2e2cb5f50b485346365bead084473bbcf7fd0028cd713e5 PASS. Contains native Nuvio.exe, player_bridge, libmpv, quickjs, engine, whisper, Usenet and WebView2 DLLs but no JVM JARs. No binary patched. Packaging blocked by missing MSVC/MSYS2/CMake/native SDK/dependencies; do not disable required components. git submodule status reports missing vendor/TorrServer mapping upstream, do not rewrite upstream .gitmodules casually. Native Graal build uses JDK25. No installer, no smoke, no release.
- Workspace contains only scoped project changes. Do not install over another Nuvio or touch DanPlus.

## Exact next actions
1. Confirm current remote branch and compile PID/log. Run the focused BrazilianPortugueseLocaleTest with portable JDK21 (Gradle :composeApp:desktopTest --tests com.nuvio.app.features.settings.BrazilianPortugueseLocaleTest). Confirm exit; rerun resource conversion if previous build overlapped XML edits. Never report PASS for incomplete tests.
2. Review remaining rows in docs-ptbr/review-queue-ml03.csv against English with contextual PT-BR, especially long technical instructions and remaining European grammar. No Gemini CLI available; use authenticated Gemini/Antigravity for economical bulk contextual review if accessible, no paid API. Never rerun seed/draft scripts over reviewed locale. Audit hardcoded user-facing Kotlin text.
3. Publish validation workflow only via already authorized GitHub credentials with permission; if blocked, ask user to approve workflow scope. CI must pass and automatic update detection remains read-only until review. Default branch change and stable release require homologation.
4. For faithful native package use upstream documented build dependencies and exact upstream native artifacts where supported; if installing MSVC/MSYS2/Graal or changing package format requires approval, stop at gate. Do not ship with missing DLLs or optional feature loss. Smoke isolated profile data, screenshots, keyboard, controller, locale selection and playback before release.

Tools: ChatGPT normal high for architecture and review; Python/Git for tests; Commander for local tasks; Gemini for bulk context review; Codex only if genuinely necessary. No paid translation API or Codex used. No tokens, personal files or logs published.

## Latest confirmed evidence
- Remote commit d449b7c2ed5a195de2d539b5c9106e7acdfa58f3 contains workflow .github/workflows/ptbr-validation.yml; GitHub connector published it without changing local OAuth scope.
- CI run https://github.com/danilopagotto82/NuvioHTPC-Brasil/actions/runs/45986614989 completed success: validate PASS, upstream PASS. Scheduled cron is NOT active until workflow is on the default branch; original fork default branch preserved.
- Final review queue: 3420 rows pending contextual review, 320 technical/identical reviewed list, 207 targeted corrections. Three additional official reference candidates not imported; no extra matches from Mobile, three from TV.
- Hardcoded UI scan: 818 heuristic candidates, confirmed some visible navigation/calendar English; actual localization remains PENDING. Details and exact mission: docs-ptbr/ML03_MISSAO_FINAL.md.
- Compile JDK21 process 22936 was active at last observation, Gradle resource generation passed and compileKotlinDesktop active. Kotlin daemon PID 6664 old generation 99.99%; thread dump shows generated-class postprocessing, no confirmed deadlock. Focused test chain PID 7336 waits up to 300 seconds for compile, runs only on BUILD SUCCESSFUL. No final result claimed. Check logs before retry. Do not kill unrelated Java processes.
- Native packaging NOT_RUN; no installer or stable release. Scope unchanged and no paid API/Codex used.
