# Experience Notes

## What worked

- Running Qoder under `Xvfb` plus `xfwm4` made desktop state reproducible.
- Electron remote debugging (`--remote-debugging-port`) exposed the onboarding DOM and enabled deterministic navigation.
- The fallback `Copy Sign In URL` notification was recoverable by reading the X clipboard with `xclip`.

## What failed

- The browser PKCE flow enforced an Aliyun slider captcha after password submission.
- Neither Chrome CDP synthetic mouse events nor X11-level `xdotool` drags passed the captcha reliably.
- Qoder eventually timed out waiting for the device authorization callback.

## Recommendations

1. Provide a captcha-free test tenant or a dedicated E2E bypass for PKCE login.
2. Expose the PKCE URL and callback status in a machine-readable CLI/debug API.
3. Add a documented startup flag to skip first-run onboarding in automated environments.
4. Consider a test-only authentication stub for CI and desktop smoke tests.
