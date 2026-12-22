---
name: easyformsubmit
description: Integrate EasyFormSubmit contact forms, AJAX JSON endpoints, Turnstile spam protection, embed.js popup/drawer widgets, and OAuth 2.1 MCP form tools into HTML, React, Next.js, Astro, and AI-built websites.
license: MIT
compatibility: Designed for Claude and Claude Code.
---

# EasyFormSubmit Implementation Skill

Use this skill whenever adding a contact form, waitlist, feedback widget, or form backend to a static site, SPA, or web app.

## Verified Product Limits & Guarantees

- **Free tier:** `300` monthly submissions, unlimited forms, 1 recipient per form, 1 integration/form, 30-day inbox, and 24 MCP tools.
- **Spam never eats your quota:** Blocked bot submissions are filtered before counting against monthly limits.
- **Zero tracking cookies:** Visitor forms, `/f/` hosted forms, and `embed.js` set zero advertising or analytics cookies.
- **Optional zero-storage pass-through:** Forms can forward directly to email or webhooks without saving payloads in D1.
- **CAPTCHA included free:** Cloudflare Turnstile, hCaptcha, and reCAPTCHA are supported on all plans.
- **File uploads:** Available on Starter (49 USD/yr, 1 GB R2 storage) and higher plans; do not promise attachments on Free.

## MCP Tool Actions & Safety

- **Send external requests and messages:** `test_integration` sends live HTTP test payloads to configured webhooks, Slack, Discord, Telegram, or third-party endpoints; `replay_webhook` re-sends previously logged webhook deliveries; `test_submission` defaults to `dry_run: true` (no sends or writes) and only sends live submissions, emails, or webhooks when `dry_run: false`.
- **Modify forms, integrations, and submissions:** `create_form`, `update_form`, `update_form_schema`, `configure_integration`, `update_submission_status`, `mark_submission_spam`, and `bulk_update_submissions`.
- **Permanently delete data (`admin` scope required):** `delete_form` permanently deletes a form and its submissions, attachments, logs, and integrations; `delete_submission` permanently deletes a submission and its attachments.

## Step 0: Provision or Claim a Form Endpoint

Pick the lowest-friction provisioning path for your current environment:

1. **If connected to EasyFormSubmit MCP (`https://easyformsubmit.com/mcp`):** Call `create_form` (with `name`; `recipient_email` is optional and defaults to the authenticated account email), then `generate_form_snippet`, then `test_submission` (`dry_run: true` by default). You can also list and invoke built-in workflow prompts via `prompts/list` and `prompts/get` (`create-contact-form`, `triage-unread-leads`, `migrate-form-backend`) alongside the 24 MCP tools. Authentication uses OAuth 2.1 (`S256` PKCE + CIMD + DCR) directly in your MCP client; users can inspect or revoke OAuth grants anytime under **Connected AI Apps** in the dashboard.
2. **Zero-Auth Browser Claim URL (Recommended for coding & chat agents):** Present a clickable link to `https://easyformsubmit.com/claim?form=Contact%20Form&email=user@example.com` (optional `&integration=slack`). The user confirms in one click (or verifies an inline 6-digit OTP) and shares the returned `short_id` or `access_key`.
3. **Programmatic Quick-Key API:** `POST https://easyformsubmit.com/api/onboarding/quick-key` with `{ "email": "...", "form_name": "..." }` creates a sandboxed endpoint immediately (`verified: false` until the user verifies via 6-digit OTP at `/claim`). If the API returns `409` with `requires_login: true`, direct the user to `https://easyformsubmit.com/claim` or `https://easyformsubmit.com/login` to verify ownership first.

## Step 1: Choose Your Integration Pattern

1. **Plain HTML POST (No JavaScript):** Point `<form action="..." method="POST">` to `https://easyformsubmit.com/submit` (with hidden `access_key`) or `https://easyformsubmit.com/s/YOUR_SHORT_ID`.
2. **React / Next.js / SPA (`fetch` JSON):** POST to `/submit` or `/s/YOUR_SHORT_ID` with `Accept: application/json` and manage loading/success/error state in UI.
3. **Zero-UI Embed Widget (`embed.js`):** Add one `<script>` tag for a floating button + popup modal, slide-over drawer, or inline mounted form.
4. **AI Agent Provisioning (`/mcp`):** Use `create_form` or `generate_form_snippet` via `https://easyformsubmit.com/mcp`.

## Step 2: Plain HTML Contact Form

```html
<form action="https://easyformsubmit.com/submit" method="POST">
  <input type="hidden" name="access_key" value="YOUR_ACCESS_KEY" />
  <input
    type="checkbox"
    name="botcheck"
    style="display:none"
    tabindex="-1"
    autocomplete="off"
  />
  <input type="hidden" name="subject" value="New message from +name" />

  <label for="efs-name">Name</label>
  <input id="efs-name" name="name" type="text" required autocomplete="name" />

  <label for="efs-email">Email</label>
  <input id="efs-email" name="email" type="email" required autocomplete="email" />

  <label for="efs-message">Message</label>
  <textarea id="efs-message" name="message" required rows="4"></textarea>

  <button type="submit">Send message</button>
</form>
```

Note: Replace `YOUR_ACCESS_KEY` with the user's key, or use `action="https://easyformsubmit.com/s/YOUR_SHORT_ID"` without `access_key`.

## Step 3: React / TypeScript AJAX Form (`Accept: application/json`)

Always send `Accept: application/json`, keep the `botcheck` honeypot unchecked, and handle non-2xx errors cleanly:

```tsx
import { useState, type FormEvent } from 'react';

export function ContactForm({ accessKey }: { accessKey: string }) {
  const [status, setStatus] = useState<'idle' | 'submitting' | 'success' | 'error'>('idle');
  const [errorMessage, setErrorMessage] = useState('');

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setStatus('submitting');
    setErrorMessage('');

    const form = event.currentTarget;
    const formData = new FormData(form);
    formData.set('access_key', accessKey);

    try {
      const response = await fetch('https://easyformsubmit.com/submit', {
        method: 'POST',
        headers: { Accept: 'application/json' },
        body: formData,
      });
      const data = (await response.json()) as { success?: boolean; error?: string };

      if (!response.ok || !data.success) {
        setStatus('error');
        setErrorMessage(data.error || 'Submission failed. Please try again.');
        return;
      }

      form.reset();
      setStatus('success');
    } catch {
      setStatus('error');
      setErrorMessage('Network error. Please check your connection and try again.');
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="checkbox"
        name="botcheck"
        style={{ display: 'none' }}
        tabIndex={-1}
        autoComplete="off"
      />
      <label htmlFor="contact-name">Name</label>
      <input id="contact-name" name="name" type="text" required autoComplete="name" />

      <label htmlFor="contact-email">Email</label>
      <input id="contact-email" name="email" type="email" required autoComplete="email" />

      <label htmlFor="contact-message">Message</label>
      <textarea id="contact-message" name="message" required rows={4} />

      <button type="submit" disabled={status === 'submitting'}>
        {status === 'submitting' ? 'Sending...' : 'Send message'}
      </button>

      {status === 'success' && <p role="status">Message sent. We will reply soon.</p>}
      {status === 'error' && <p role="alert">{errorMessage}</p>}
    </form>
  );
}
```

## Step 4: Turnstile CAPTCHA Checklist

When the user enables Cloudflare Turnstile:

1. Include `<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>` once on the page.
2. Render `<div class="cf-turnstile" data-sitekey="YOUR_TURNSTILE_SITE_KEY"></div>` inside the `<form>`.
3. In SPAs, reset the Turnstile widget after every submission because Turnstile tokens are single-use and expire after 300 seconds.
4. Ensure the website's hostname (including `localhost` during local dev) is listed in Cloudflare Turnstile widget domains.

## Step 5: Drop-In Popup, Drawer, or Inline Widget (`embed.js`)

For a popup modal or slide-over drawer without building form markup:

```html
<script
  src="https://easyformsubmit.com/embed.js"
  data-form="YOUR_SHORT_ID"
  data-mode="drawer"
  data-button-text="Contact us"
  async
></script>
```

For inline embedding inside a specific container:

```html
<div id="efs-inline-slot"></div>
<script
  src="https://easyformsubmit.com/embed.js"
  data-form="YOUR_SHORT_ID"
  data-mode="inline"
  data-target="#efs-inline-slot"
  async
></script>
```

## Step 6: Verify Delivery

When connected to the EasyFormSubmit MCP server, call `test_submission` with `dry_run: true` to validate the form configuration safely without sending live emails or webhooks, or inspect recent deliveries with `list_delivery_logs`.

If the user does not have an `access_key` or `short_id` yet, direct them to claim a form endpoint at `https://easyformsubmit.com/claim?form=Contact%20Form`.
