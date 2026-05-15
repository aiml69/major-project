# Deploying to Railway

Railway is a modern cloud platform that makes deploying Python applications simple and fast. This guide walks you through deploying the Bengaluru Water Logging Prediction System.

## Prerequisites

- GitHub account (for hosting your code)
- Railway account (free signup at railway.app)
- Git installed locally

## Step-by-Step Deployment

### 1. Push Code to GitHub

First, ensure all changes are committed and pushed to your GitHub repository:

```bash
cd /vercel/share/v0-project
git add -A
git commit -m "Deploy: Prepare for Railway deployment"
git push origin main
```

If you haven't set up GitHub yet:
```bash
# Initialize git and push
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/waterlog-prediction.git
git push -u origin main
```

### 2. Create Railway Project

1. **Go to Railway Dashboard**: https://railway.app/dashboard
2. **Click "New Project"**
3. **Select "Deploy from GitHub"**
4. **Authorize Railway** to access your GitHub account
5. **Select the repository** (waterlog-prediction or your repo name)
6. **Select the branch** (main)
7. Railway will auto-detect it's a Python project

### 3. Configure Environment Variables

In Railway dashboard:

1. **Click on your project**
2. **Go to "Variables" tab**
3. **Add these variables**:

```
FLASK_ENV=production
FLASK_DEBUG=false
SERVER_HOST=0.0.0.0
ALERT_THRESHOLD=0.60
OWM_API_KEY=your_openweathermap_key_here  (optional - for real weather)
```

### 4. Deploy

Railway will automatically:
- Detect it's a Python project
- Install dependencies from `requirements.txt`
- Run `gunicorn` based on `Procfile`
- Start the server on dynamic port
- Set up HTTPS with automatic SSL certificate

**Deployment should complete in 2-5 minutes.**

## Accessing Your Application

Once deployed:

1. **Get your URL**:
   - In Railway dashboard, click your project
   - Look for "Deployments" tab
   - Copy the URL under "Domains"

2. **Access the dashboard**:
   ```
   https://your-app-name.up.railway.app
   ```

3. **Test the API**:
   ```bash
   curl https://your-app-name.up.railway.app/api/predictions
   curl https://your-app-name.up.railway.app/api/summary
   ```

## Monitoring Deployment

### View Logs
In Railway dashboard:
1. Click your project
2. Go to "Deployments" tab
3. Click the active deployment
4. View real-time logs

### Common Issues

**Build fails with "numpy" error:**
- This is normal, Railway handles wheel compilation
- Check logs for details
- Usually resolves on retry

**Models not found:**
```bash
# Ensure models/ directory is committed
git add models/
git commit -m "Include ML models"
git push
```

**Port binding error:**
- Railway sets `PORT` environment variable automatically
- `Procfile` and `app.py` handle this correctly
- No action needed

## Scaling

### Increase Performance
In Railway dashboard:
1. Click your project
2. Go to "Settings"
3. **Increase CPU/RAM** if needed
4. Add **replicas** for load balancing

### Monitoring
- **View CPU/RAM usage**: Deployments tab
- **Check error rates**: Logs tab
- **Set up alerts**: Settings tab

## Custom Domain (Optional)

To add your custom domain:

1. In Railway, go to your project
2. Click "Settings"
3. Add "Custom Domain"
4. Point your domain's DNS to Railway
5. Railway auto-manages SSL

## Updating Your Application

After making changes:

```bash
# Make your changes
git add -A
git commit -m "Update: Your changes"
git push origin main
```

Railway will automatically:
- Detect the new push
- Rebuild and redeploy
- No downtime with rolling updates

## Rollback

If deployment goes wrong:

1. In Railway dashboard
2. Go to "Deployments" tab
3. Click a previous deployment
4. Click "Redeploy"

## Advanced: Custom Build Configuration

To customize the build process, create `railway.json`:

```json
{
  "$schema": "https://railway.schema.json",
  "build": {
    "builder": "dockerfile"
  }
}
```

This file is already included - no changes needed.

## Performance Tips

1. **Use Redis for caching** (optional upgrade):
   ```python
   from redis import Redis
   redis = Redis.from_url(os.environ.get("REDIS_URL"))
   ```

2. **Add Sentry for error tracking**:
   ```bash
   pip install sentry-sdk
   ```
   Then initialize in app.py:
   ```python
   import sentry_sdk
   sentry_sdk.init("your_sentry_dsn")
   ```

3. **Enable gzip compression**:
   Railway handles this automatically with gunicorn

## Cost Estimates

Railway pricing (as of 2024):
- **Free tier**: $5/month credit (usually covers small apps)
- **Pay-as-you-go**: Starting at $0.0000012/CPU-hour
- **Professional database**: Included with PostgreSQL ($5/mo)

Your water logging app will use minimal resources, likely free tier is sufficient.

## Support

- **Railway Docs**: https://docs.railway.app
- **Community**: https://railway.app/community
- **Status**: https://railway.app/status

## Next Steps

1. ✅ Push code to GitHub
2. ✅ Create Railway project
3. ✅ Configure variables
4. ✅ Monitor deployment
5. ✅ Access your app
6. (Optional) Set up custom domain
7. (Optional) Add database integration

---

**Questions?** Check the Railway documentation or join the Railway community Discord.
