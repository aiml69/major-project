# Complete Deployment Guide - Bengaluru Water Logging Prediction System

This guide provides step-by-step instructions to deploy your application to Railway (recommended) or other cloud platforms.

## Quick Summary

Your application is **production-ready** and configured for Railway deployment. The setup includes:
- ✅ Gunicorn WSGI server (production web server)
- ✅ Procfile (tells Railway how to run the app)
- ✅ railway.json (Railway configuration)
- ✅ Environment variables setup
- ✅ Dynamic port binding for cloud deployment

## Prerequisites

Before deploying, ensure you have:

1. **GitHub Account** - To host your code
2. **Railway Account** - Free signup at https://railway.app
3. **Git Installed** - For version control
4. **OpenWeatherMap API Key** (Optional) - For real weather data
   - Get free key at https://openweathermap.org/api

## Deployment Options

### Option 1: Railway (Recommended) ⭐

**Why Railway?**
- ✅ Easiest Python deployment
- ✅ Automatic HTTPS/SSL
- ✅ Instant scaling
- ✅ GitHub integration
- ✅ $5/month free tier
- ✅ No credit card for free tier
- ✅ 2-5 minute deployment

**[Go to RAILWAY_DEPLOY.md](./waterlog_project/waterlog/RAILWAY_DEPLOY.md) for detailed Railway guide**

### Option 2: Docker Locally

Run on your machine or private server:

```bash
cd waterlog_project/waterlog
docker-compose up -d
# Access at http://localhost:5000
```

### Option 3: AWS Elastic Beanstalk

For enterprise-grade deployment:

```bash
# Install EB CLI
pip install awsebcli

# Initialize and deploy
eb init -p python-3.11 waterlog
eb create waterlog-env
eb deploy
```

### Option 4: Heroku (Legacy)

Note: Heroku free tier ended. Use Railway instead.

```bash
heroku login
heroku create your-waterlog-app
git push heroku main
```

---

## Step-by-Step: Railway Deployment

### 1. Prepare Your Code

```bash
# Navigate to project
cd /vercel/share/v0-project

# Ensure everything is committed
git status

# All changes should show as committed
# If not, run:
git add -A
git commit -m "Deploy: Ready for production"
```

### 2. Create GitHub Repository

**If you don't have one already:**

```bash
# Initialize git (if not already done)
git init
git add .
git commit -m "Initial commit - Bengaluru Water Logging System"

# Create repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/waterlog-prediction.git
git branch -M main
git push -u origin main
```

**Expected output:**
```
* [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

### 3. Create Railway Project

1. **Visit Railway Dashboard**: https://railway.app/dashboard
2. **Click "New Project"**
3. **Select "Deploy from GitHub"**
4. **Authorize Railway** to access your GitHub account
5. **Select repository**: `your-username/waterlog-prediction`
6. **Select branch**: `main`
7. **Railway will auto-detect Python** and start building

### 4. Configure Environment Variables

In Railway Dashboard:

1. **Click your project**
2. **Select the "waterlog" service**
3. **Go to "Variables" tab**
4. **Add these environment variables**:

```bash
FLASK_ENV=production
FLASK_DEBUG=false
SERVER_HOST=0.0.0.0
ALERT_THRESHOLD=0.60
REFRESH_INTERVAL=30
```

**Optional - for real weather data:**
```bash
OWM_API_KEY=your_openweathermap_api_key
```

### 5. Monitor Deployment

In Railway:
1. **Go to "Deployments" tab**
2. **Watch the build process** (usually 2-5 minutes)
3. **Check logs** for any errors
4. **Once "Running"** - deployment is complete!

### 6. Get Your Live URL

In Railway:
1. **Click your project**
2. **Look for "Domains" section**
3. **Copy the URL** (e.g., `https://waterlog-prediction.up.railway.app`)
4. **Test it**:
   ```bash
   curl https://waterlog-prediction.up.railway.app/api/summary
   ```

---

## Testing Your Deployment

### Test Dashboard

```bash
# Open in browser
https://your-app-url.up.railway.app
```

### Test API Endpoints

```bash
# Get all predictions
curl https://your-app-url.up.railway.app/api/predictions

# Get summary
curl https://your-app-url.up.railway.app/api/summary

# Get specific zone
curl https://your-app-url.up.railway.app/api/zone/z01

# Refresh predictions
curl -X POST https://your-app-url.up.railway.app/api/refresh
```

### Expected Responses

**API should return JSON:**
```json
{
  "total_zones": 15,
  "risk_counts": {
    "Low": 15,
    "Medium": 0,
    "High": 0,
    "Extreme": 0
  },
  "highest_risk_zone": "Sarjapur Road",
  "highest_probability": 0.248,
  "alert_count": 0,
  "last_updated": "2026-05-15T10:25:57.202499"
}
```

---

## Production Checklist

Before going live, verify:

- [ ] **Code committed to GitHub**
  ```bash
  git status  # should show "nothing to commit"
  ```

- [ ] **Railway project created**
  - Check at https://railway.app/dashboard

- [ ] **Environment variables set**
  - FLASK_ENV=production
  - FLASK_DEBUG=false
  - All variables configured

- [ ] **Deployment successful**
  - Status shows "Running"
  - No errors in logs

- [ ] **APIs responding**
  ```bash
  curl https://your-app-url/api/summary
  # should return JSON with zones
  ```

- [ ] **Dashboard loads**
  - Browser shows map and charts
  - No console errors (F12 to check)

- [ ] **Models loaded**
  - Predictions showing (not null)
  - Risk calculations working

---

## Monitoring & Logs

### View Real-Time Logs

**In Railway Dashboard:**
1. Click your project
2. Click the active deployment
3. Scroll through logs
4. Logs update in real-time

### Common Log Messages

**Expected (Normal):**
```
Loading ML models...
Running initial prediction...
Starting background refresh thread...
=== Bengaluru Water Logging Prediction System ===
```

**Warning Signs:**
```
Model loading failed         → Check models/ directory committed
ModuleNotFoundError          → Missing dependency in requirements.txt
Port already in use          → Railway handles this, not an issue
Memory limit exceeded        → Upgrade Railway plan
```

### Set Up Alerts

**In Railway:**
1. Go to "Settings"
2. Add "Alerts"
3. Notify on deployment failure
4. Get email notifications

---

## Updating Your Application

### Make Changes Locally

```bash
# Make code changes
vim app.py  # or your editor

# Test locally
python app.py
# Should work without errors
```

### Push to Production

```bash
# Stage changes
git add -A

# Commit with descriptive message
git commit -m "feat: Add new feature description"

# Push to GitHub
git push origin main
```

**Railway automatically:**
- Detects the new push
- Rebuilds the application
- Deploys with zero downtime
- Updates live URL

---

## Scaling Up

### Increase Performance

**More CPU/RAM:**
1. In Railway, go to Settings
2. Change "Compute Plan"
3. Upgrade from Starter to Pro
4. Auto-scales on deploy

**Add Database (Optional):**
1. In Railway, click "New Service"
2. Select "PostgreSQL"
3. Copy connection string to variables
4. Use in app.py

**Add Redis Cache (Optional):**
1. In Railway, click "New Service"
2. Select "Redis"
3. Copy URL to variables
4. Use for caching predictions

---

## Custom Domain Setup

To use your own domain:

### Step 1: Add Domain in Railway

1. In Railway, go to your project
2. Click "Settings"
3. Add "Custom Domain"
4. Enter your domain (e.g., `flood-predict.com`)

### Step 2: Update DNS

At your domain registrar (GoDaddy, Namecheap, etc.):

1. Go to DNS settings
2. Add CNAME record:
   - Name: `@` (or your subdomain)
   - Value: `(provided by Railway)`
3. Wait 24-48 hours for DNS propagation

### Step 3: Verify

```bash
# Check CNAME
nslookup flood-predict.com

# Should resolve to Railway's servers
```

Railway auto-manages SSL certificate for your domain.

---

## Troubleshooting

### Issue: Build Failed

**Check logs:**
1. Go to Deployments
2. Click failed deployment
3. Scroll to error message

**Common causes:**
- Missing `requirements.txt` dependency
  - Solution: Add to requirements.txt, push
- Python version mismatch
  - Solution: Railway defaults to Python 3.11 (fine)
- Models directory not committed
  - Solution: `git add models/ && git push`

### Issue: Application Crashes

**Check logs for:**
```
ModuleNotFoundError: No module named 'flask'
→ Solution: Verify requirements.txt is complete

FileNotFoundError: models/rf_model.pkl
→ Solution: Ensure models/ directory is in repo
```

### Issue: Slow Response

**Check Railway metrics:**
1. Go to your project
2. Click "Metrics" tab
3. Check CPU and Memory usage
4. If high, upgrade compute plan

### Issue: Out of Memory

**Error:** `MemoryError` or `Process exited with code 137`

**Solutions:**
1. Upgrade Railway plan (more RAM)
2. Enable model caching (reduce duplicate loading)
3. Clear old history in app.py:
   ```python
   if len(_state["history"]) > 20:  # reduce to 10
       _state["history"].pop(0)
   ```

### Issue: Models Not Loading

**Check models directory:**
```bash
ls -la models/
# Should show:
# - rf_model.pkl
# - xgb_model.pkl
# - scaler.pkl
# - features.pkl
```

**If missing:**
```bash
git add models/
git commit -m "Include ML models"
git push origin main
```

---

## Performance Optimization

### Enable Compression

Railway + Gunicorn automatically gzip compress responses.

### Add Caching Header

**In app.py, add:**
```python
@app.after_request
def set_cache(response):
    response.headers['Cache-Control'] = 'public, max-age=30'
    return response
```

### Monitor Performance

**Check in Railway:**
- CPU usage should be <20%
- Memory <50%
- If higher, upgrade plan

---

## Cost Estimates

### Railway Pricing

- **Free Tier**: $5/month credit (covers most apps)
- **Starter**: $8/month
- **Pro**: $20/month + pay-as-you-go
- **Database**: Additional $5-20/month

**Your app typical cost:**
- CPU: ~$0.0000012/hour = ~$1/month
- Memory: Minimal
- **Total**: Usually free with $5 credit

---

## Rollback (If Something Goes Wrong)

### Revert to Previous Version

**In Railway:**
1. Go to "Deployments" tab
2. Find a previous successful deployment
3. Click "Redeploy"
4. Wait for deployment to complete
5. You're back to previous version!

**No manual rollback needed** - Railway handles it.

---

## Monitoring & Alerts

### Set Up Sentry (Error Tracking)

1. Sign up at https://sentry.io (free tier available)
2. Create project (select "Python > Flask")
3. Copy DSN
4. In Railway variables, add: `SENTRY_DSN=your_dsn`
5. Add to app.py:
   ```python
   import sentry_sdk
   sentry_sdk.init(os.environ.get("SENTRY_DSN"))
   ```

### View Errors

- All errors sent to Sentry dashboard
- Email alerts on new errors
- Track error trends

---

## Next Steps After Deployment

1. **Test thoroughly**
   - All API endpoints
   - Dashboard loads correctly
   - Models predicting accurately

2. **Set up monitoring**
   - Railway alerts
   - Sentry for errors
   - Custom domain (if desired)

3. **Optimize performance** (if needed)
   - Add caching
   - Upgrade compute plan
   - Monitor logs

4. **Add data persistence** (optional)
   - PostgreSQL database
   - Save predictions history
   - Track zone statistics

5. **Scale to production**
   - Add load balancing
   - Multiple replicas
   - Cache layer with Redis

---

## Support & Resources

- **Railway Docs**: https://docs.railway.app
- **Flask Docs**: https://flask.palletsprojects.com/
- **Gunicorn Docs**: https://gunicorn.org/
- **GitHub Help**: https://docs.github.com/

---

## Summary

Your Bengaluru Water Logging Prediction System is ready for production!

**Deployment path:**
1. Push code to GitHub ✅
2. Create Railway project ✅
3. Configure variables ✅
4. Deploy (automatic) ✅
5. Test your live app ✅

**Expected time:** 5-10 minutes total

**Result:** Live, production-ready flood prediction system at `https://your-app.up.railway.app`

Good luck! 🚀
