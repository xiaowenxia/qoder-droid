# Experience Notes

## Summary

This run proved that Qoder can be installed, launched, and navigated into its sign-in flow inside a headless Linux desktop environment. The main blocker was not application startup, but the external browser anti-bot challenge in the PKCE login path.

## Positive observations

- Qoder startup was stable once `Xvfb` and `xfwm4` were established.
- Electron remote debugging made the onboarding screens scriptable and observable.
- Qoder logs were sufficiently descriptive to pinpoint the final failure as `pkce_login_timeout`.
- The fallback login URL notification is valuable for recovery and should remain part of the product.

## Pain points

- First-run onboarding is difficult to automate without CDP or a dedicated bypass.
- Authentication depends on a browser captcha that is hostile to unattended QA.
- Browser-side success/failure is not surfaced back into Qoder with a robust machine-readable status channel.

## Suggested improvements

### Product improvements

1. Add a test-mode authentication provider or bypass token exchange for internal QA.
2. Offer a startup argument to disable onboarding and workspace trust prompts.
3. Emit richer structured auth telemetry (e.g. `auth_started`, `captcha_required`, `callback_received`, `auth_timeout`).

### Automation improvements

1. Reuse Electron CDP as the default automation layer for Qoder UI state changes.
2. Keep `xclip` available in the base image because it was necessary to recover the sign-in URL.
3. Capture browser screenshots immediately after each auth state transition to reduce ambiguity during captcha debugging.
