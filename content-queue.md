## 🚨 PRIORITY ALERT — 2026-07-12 (unresolved since 2026-07-09T18:26:58Z)

**CRITICAL: YouTube Data API OAuth token still expired.** The refresh token in `videos/youtube_token.json` still fails with `invalid_grant` (token expired or revoked) — confirmed again on this run, 3 days after first detected. This cannot be auto-fixed. Robert needs to re-run `videos/youtube_auth.py` to re-authorize and get a fresh refresh token. Likely cause: the Google Cloud OAuth app is still in "Testing" publishing status, which limits refresh tokens to a 7-day lifetime.

Note: this only affects the direct YouTube Data API credential used for quota checks / direct API calls. Blotato's own YouTube connection is separate and is still publishing successfully (1 video posted to YouTube in the last 24h, well under the 10-posts/24h limit).

**Secondary (non-critical):** fal.ai balance-check endpoint (`https://api.fal.ai/v1/billing/balance`) is still returning 404 Not Found (tried 3 alternate endpoints this run, all failed). Could not verify fal.ai credit balance — worth checking manually and updating the monitor script's endpoint against current fal.ai docs.

See `videos/analytics/rate-limits.json` for full detail. `rate-limits.json` overall status remains RED.

---

## Content Queue - Fed Life Unfiltered
Last updated: 2026-07-12

### Ready to Produce (Top Priority)

1. Fired Feds Still Can't Find Work — One Year Later - Score: 22/25 - Source: govexec.com ("They were told they'd move on...") - Topic: DOGE
   Brief: A year after DOGE mass layoffs, many terminated federal employees say they still haven't landed new jobs despite being told the transition would be smooth — strong relatability and emotional hook for anyone who lived through the RIFs.

2. Disabled DOJ Employees Sue Over Revoked Telework - Score: 21/25 - Source: federalnewsnetwork.com / govexec.com (DOJ/EOIR class action filed 2026-06-03) - Topic: RTO
   Brief: Two DOJ immigration court (EOIR) employees who'd had approved disability telework accommodations for years had them abruptly denied under strict RTO enforcement — now the named plaintiffs in a Rehabilitation Act class-action. Fresher than prior "can they cancel your accommodation" explainers because it's an active, named lawsuit.

3. The Hiring Rule That Made Disabled Feds DOGE's First Target - Score: 21/25 - Source: govexec.com ("A hiring rule meant to help...") - Topic: DOGE
   Brief: Schedule A, a hiring authority meant to help people with disabilities land federal jobs, ended up flagging them for mass firings — the very accommodation that got them hired became a reason they got cut. Strong irony/injustice hook, unique angle not yet covered.

### Backlog

4. EPA "Declaration of Dissent" Whistleblowers Fight Back - Score: 17/25 - Source: federalnewsnetwork.com - Topic: Whistleblower
   Brief: EPA employees suspended, then some fired, after publicly signing a dissent letter against agency leadership have filed 15 OSC complaints and a separate MSPB case alleging First Amendment and whistleblower-protection violations. Lower uniqueness score since whistleblower retaliation is already a heavily covered category — hold for a slow news day.

5. OWCP Claims Still Take Months as Backlog Grows - Score: 14/25 - Source: multiple OWCP legal/medical advisory sites (Devadoss Law, Federal Injury Group, OWCP Connect) - Topic: OWCP
   Brief: General explainer on why OWCP claims routinely stretch 3-12 months (incomplete forms, missing medical evidence, regional office backlogs) with 100k+ new claims filed per year. No single viral story behind it — treat as a generic informational fallback, not a priority pull, since OWCP denial has already been covered twice (owcp-denied-chat, owcp-ca1-ca2-chat).

### Already Produced

- Can Your Agency Cancel Your Telework Accommodation? (auto-20260709) — RTO/EEOC
- Probationary Fed Wins 6-Figure Disability Settlement (auto-20260709) — Probationary/disability
- 15,500 Fed Workers Wait MONTHS for Disability Accommodations (auto-20260710) — EEOC/disability backlog
- OPM Wants to Make It Easier to Fire Federal Workers (auto-20260710) — OPM/firing rules
- OWCP denied claim walkthrough (owcp-denied-chat) — OWCP
- OWCP CA-1/CA-2 forms explainer (owcp-ca1-ca2-chat) — OWCP
- RTO: 240 hours, appeal, CFS, mental health, rescinded, spinal injury (rto-*-chat, 6 videos) — RTO
- EEOC telework explainer (eeoc-telework) — EEOC
- FMLA denied (fmla-denied) — FMLA
- HHS 9k backlog / HHS fired 10k (hhs-9k-backlog, hhs-fired-10k) — HHS/DOGE
- NLRB whistleblower, general whistleblower chat, Air Force suspension pt1-3, DOGE retaliation (nlrb-whistleblower, whistleblower-chat, af-suspension-pt1/2/3, doge-retaliation) — Whistleblower
- DOGE AI contracts, DOGE ChatGPT use (doge-ai-contracts, doge-chatgpt) — DOGE
- Schedule F explainer (schedule-f-chat) — Schedule F
- Sick leave denied (sick-leave-chat) — Leave
- SSA reasonable accommodation (ssa-ra-chat) — Accommodation
- Retire now? (retire-now-chat) — Retirement
- Feds running the office (feds-running-office) — General
- Heating pad chat / iMessage motion test (heating-pad-chat, imessage-motion) — format tests, not story content
