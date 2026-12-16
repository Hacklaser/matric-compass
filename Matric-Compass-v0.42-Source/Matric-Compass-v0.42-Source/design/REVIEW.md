# Matric Compass v0.42 — private review build

**Release hold:** the installed app, live web app, download server, signed public feed, and stores have not changed. Use this review build only to inspect proposed changes. It keeps v0.42's 26-university fee records and existing privacy notice.

## Try it
1. Open Matric-Compass-v0.42-Private-Preview.html locally in Chrome. Agree to the existing notice and complete or skip the tutorial. Try sample marks in Results, save, then visit APS and Funding.
2. In Settings select **Show test banner**. Return to Dashboard. It should sit above the tabs, and it should disappear when you leave Dashboard, go offline, or turn the preview off. This is a non-clickable mock only. No ad SDK, ad IDs, tracking, impressions or payouts are included.
3. Compare the share preview PNG for the proposed web link. The metadata points to a proposed /share/matric-compass.png endpoint that is **not published**. Verify that file loads publicly and that social crawlers can see it only after approval.

## Changes prepared
- Shared royal-blue styling, improved text readability, narrow-screen and wrapping checks, visible focus, skip link, and stable full-height sizing while preserving reduced motion and the current offline flows.
- University-fee feed support for this candidate: optional universityApplicationFees entries use [type, text, note, officialSource] for an existing university. Import occurs only after catalogue-signature and revision checks; fee URLs must come from the institution's existing official admissions sources. The candidate shows bundled fee records whenever no reviewed override exists.
- The published APK cannot read the new university fee field. A future update to the same Android app is required once if the owner chooses to put the reader on existing phones. No APK was generated for this review.
- No new admissions or funding evidence was promoted to live eligibility. Recent research and test data remain separate.

## Release checks, after owner approval
- Keep the existing signing key private; do not share it, and do not store it in the repository. Ensure publishing credentials are scoped, review-only automation has no production write access, and production has a separate manual release step.
- Run the private browser regression script; verify the reviewed catalogue revision and last-known-good data; test in a preview. Test small Android devices, larger font settings, offline app launch, backups and update-over-existing saved marks on a physical device before any Android release.
- For banner monetisation, verify AdMob/Petal merchant setup and app-specific IDs, use provider test ads first, and review privacy disclosures for the SDK and age/consent settings before loading production ads. Keep the app account-free and do not send marks to an ad network.
- If a data rollback is needed, use last-known-good content with a new higher signed revision. If a UI rollback is needed, restore the last known-good Worker version or plan a separately signed Android update. Recheck traffic and the public response after any approved release.

## Automation
The weekly automation map is a separate staged plan, not turned on here. Reuse a private source register and manual approval before live data changes. The read-only release checker verifies the web shell, CSP and signed catalogue; it does not publish. No GitHub repository, credentials, ad services, or scheduled jobs were created for this build.
