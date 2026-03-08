# Qoder E2E Test Summary

- Execution ID: 40c5c6e5-9a54-41a0-a8b5-7b456724971c
- Status: AUTH_FAILED
- Started At (UTC): 2026-03-08T07:43:50+00:00
- Updated At (UTC): 2026-03-08T08:37:28.251410+00:00

## Step Status

- Step 1 Environment Preparation: PASSED
- Step 2 Authentication: FAILED (`AUTH_FAILED`)
- Step 3 Core Function Test: SKIPPED (blocked by authentication failure)
- Step 4 Data Collection and Submission: IN_PROGRESS

## Authentication Findings

- Qoder successfully reached the in-app `Sign in` flow after onboarding automation.
- The app launched a PKCE login flow in an external browser.
- Email and password entry succeeded in the browser automation path.
- The flow was blocked by an Aliyun slider captcha that could not be solved reliably in this autonomous environment.
- Qoder renderer log recorded `pkce_login_timeout`.

## Evidence

- `logs/error_screenshots/qoder_sign_in_prompt.png`
- `logs/error_screenshots/browser_sign_in_page.png`
- `logs/error_screenshots/browser_captcha_gate.png`
- `logs/error_screenshots/browser_captcha_retry.png`
