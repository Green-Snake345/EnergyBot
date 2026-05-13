# Vercel Web Analytics Setup Guide

This document explains how to complete the Vercel Web Analytics setup for ForzaBot.

## What Was Implemented

1. **HTML Template Created**: Added `templates/index.html` with a proper HTML page that includes the Vercel Analytics script
2. **Flask Webserver Updated**: Modified `webserver.py` to serve the HTML template instead of plain text

## How to Complete the Setup

Since this is a Python-based Discord bot with a Flask webserver (not a typical JavaScript frontend), Vercel Web Analytics is implemented using the HTML5 script approach as documented in the official Vercel quickstart guide.

### Step 1: Enable Web Analytics in Vercel Dashboard

1. Log in to your [Vercel Dashboard](https://vercel.com/dashboard)
2. Navigate to your project
3. Go to the **Analytics** tab
4. Enable **Web Analytics**
5. Vercel will provide you with a unique analytics script path (e.g., `/_vercel/insights/script.js` or a custom path like `/_vercel/insights/[unique-id]/script.js`)

### Step 2: Update the Analytics Script Path

Open `templates/index.html` and replace the placeholder script path with your unique path:

```html
<!-- Current placeholder -->
<script defer src="/_vercel/insights/script.js"></script>

<!-- Replace with your unique path from Vercel dashboard -->
<script defer src="/_vercel/insights/[your-unique-path]/script.js"></script>
```

### Step 3: Deploy to Vercel

Deploy your application to Vercel:

```bash
# Install Vercel CLI if you haven't already
npm i -g vercel

# Deploy
vercel deploy
```

### Step 4: Verify Analytics

1. Visit your deployed application's URL
2. Open browser Developer Tools (F12)
3. Go to the Network tab
4. Look for a request to `/_vercel/insights/view` or similar
5. After a few days of visitors, analytics data will appear in your Vercel dashboard

## Important Notes

- **This project is a Python Discord bot**, not a typical web application. The analytics will only track visits to the Flask webserver endpoint (the status page).
- The analytics script is designed for client-side tracking and will track page views on the web interface.
- The Discord bot functionality itself will not be tracked by Vercel Web Analytics (as it's not web traffic).
- If you deploy this on platforms other than Vercel, the analytics script may not work as expected.

## Troubleshooting

- **Analytics not showing data**: Wait at least a few days after deployment, as Vercel mentions data takes time to accumulate.
- **Script not loading**: Ensure you've correctly updated the script path from your Vercel dashboard.
- **404 errors on analytics script**: Verify that Web Analytics is enabled in your Vercel project settings.

## Reference

- [Vercel Web Analytics Quickstart](https://vercel.com/docs/analytics/quickstart)
- [Vercel Web Analytics Documentation](https://vercel.com/docs/analytics)
