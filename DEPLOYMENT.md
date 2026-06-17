# Deployment Guide

## Prerequisites

- Git repository initialized and pushed to GitHub
- Vercel account (https://vercel.com)
- OpenAI API key
- Node.js 18+ and Python 3.9+

## Deployment Steps

### 1. Push to Git

```bash
git add .
git commit -m "Initial commit: AI Retail Intelligence Platform"
git push origin main
```

### 2. Deploy Frontend + Backend to Vercel

#### Option A: Using Vercel CLI

```bash
npm i -g vercel
vercel --prod
```

#### Option B: Using Vercel Dashboard

1. Go to https://vercel.com/new
2. Select "Import Git Repository"
3. Choose your GitHub repository
4. Vercel will auto-detect the project structure
5. Add Environment Variables:
   - `OPENAI_API_KEY`: Your OpenAI API key
   - `EMAIL_USER`: Your email (if using email features)
   - `EMAIL_APP_PASSWORD`: Your app password
   - `FRONTEND_ORIGINS`: `https://yourdomain.vercel.app`
6. Click "Deploy"

### 3. Configure Environment Variables in Vercel

In Vercel Dashboard → Project Settings → Environment Variables:

- Add all required variables from `.env.example`
- Never commit `.env` files with real values

### 4. Post-Deployment

- Test the deployment: `https://your-project.vercel.app`
- Frontend will be auto-deployed
- Backend API will be available on the same domain

## Local Development

```bash
# Install dependencies
cd backend && pip install -r requirements.txt
cd ../frontend && npm install

# Run backend
cd backend && python run.py

# Run frontend (in another terminal)
cd frontend && npm run dev
```

## Production Notes

- Backend runs on port 3000 on Vercel (configured in `vercel.json`)
- Frontend is served from `frontend/dist`
- All environment variables should be set in Vercel Dashboard
- Database and vector store are generated on first run
