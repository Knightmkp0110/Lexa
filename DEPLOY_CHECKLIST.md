# LEXA Deployment Checklist

This document outlines the step-by-step manual process for rolling out the LEXA Cybersecurity Engine leveraging free-tier hosting for full CI/CD automation.

## 1. Local Pre-Flight Checks
- [ ] Push local `main` branch to your GitHub Repository.
- [ ] Confirm your repository contains `.github/workflows/`, `render.yaml`, and `frontend/vercel.json`.

## 2. Render Dashboard Setup (Backend)
1. Sign up/Log in to [Render.com](https://render.com).
2. Click **New +** and select **Blueprint**.
3. Connect your GitHub repository containing LEXA.
4. Render will detect `render.yaml`. Click **Apply**.
5. Wait for the initial deployment to complete (it will likely crash until we provide the API key, but we need the URL).
6. Go to your newly created **lexa-backend** web service on your Render Dashboard.
7. Click **Environment**.
8. Click **Add Environment Variable**:
   - `VIRUSTOTAL_API_KEY` - Get this by signing up for a free account at [VirusTotal](https://www.virustotal.com/gui/join-us), navigating to your profile icon -> API Key.
9. Click **Save Changes** and allow the server to restart successfully.
10. Click **Settings** on the left menu. Scroll down to **Deploy Hook**. 
11. Copy the Deploy Hook URL. You will need this for GitHub Secrets later.

## 3. Vercel Dashboard Setup (Frontend)
1. Sign up/Log in to [Vercel](https://vercel.com).
2. Click **Add New...** -> **Project**.
3. Import your LEXA GitHub Repository.
4. Expand **Build and Output Settings**.
   - Confirm **Framework Preset** is Vite.
   - Expand **Environment Variables** and add:
     - `VITE_API_URL` - Set this to the public URL of your Render backend (e.g., `https://lexa-backend-xyz.onrender.com`).
5. Click **Deploy**. Vercel will build and launch your frontend.

## 4. GitHub Actions CI/CD Pipeline Configuration
To enable the automated pipelines defined in `.github/workflows`:

1. Go to your GitHub Repository -> **Settings** -> **Secrets and variables** -> **Actions**.
2. Click **New repository secret** and add the following:
   - `RENDER_DEPLOY_HOOK_URL`: The webhook URL you copied from step 2.11.
   - `VITE_API_URL`: The same Render URL you mapped in Vercel.
   - `VERCEL_TOKEN`: Generate this at [Vercel Account Tokens](https://vercel.com/account/tokens).
   - `VERCEL_ORG_ID`: Locate your Org ID in your Vercel Project Settings.
   - `VERCEL_PROJECT_ID`: Locate your Project ID in your Vercel Project Settings.

## 5. Deployment Verification
- [ ] Make a small text change in `frontend/src/App.jsx` and push to `main`.
- [ ] Open the **Actions** tab in GitHub. Verify both the `Backend CI/CD` and `Frontend CI/CD` workflows successfully trigger and pass their checks.
- [ ] Navigate to your live Vercel URL and run a test Threat Analysis to confirm the live backend API intercepts it successfully.
