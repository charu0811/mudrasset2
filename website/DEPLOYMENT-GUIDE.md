# 🚀 How to Upload to GitHub and Deploy to Cloudflare

## Step 1: Install Git (If not already installed)

### On Mac:
1. Open Terminal
2. Type: `git --version`
3. If not installed, it will prompt you to install

### On Windows:
1. Download from: https://git-scm.com/download/win
2. Install with default settings

---

## Step 2: Create a GitHub Account

1. Go to https://github.com
2. Click "Sign up"
3. Create your account (it's FREE!)

---

## Step 3: Create a New Repository on GitHub

1. Login to GitHub
2. Click the **"+"** icon (top right) → **"New repository"**
3. Repository name: `mundra-asset-website`
4. Description: `Professional Mundra Asset Website`
5. Choose: **Public** (for free hosting)
6. ✅ Check "Add a README file"
7. Click **"Create repository"**

---

## Step 4: Upload Files to GitHub

### Method A: Using GitHub Desktop (EASIEST - Recommended!)

1. **Download GitHub Desktop**
   - Go to: https://desktop.github.com
   - Install and sign in with your GitHub account

2. **Clone Your Repository**
   - Click: File → Clone Repository
   - Select `mundra-asset-website`
   - Choose where to save it on your computer
   - Click "Clone"

3. **Copy Your Files**
   - Open the cloned folder on your computer
   - Copy ALL files from `/Users/charukant/Downloads/mundrasset /website/` 
   - Paste into the cloned repository folder
   - **IMPORTANT**: Copy the contents, not the "website" folder itself

4. **Commit and Push**
   - GitHub Desktop will show all changes
   - In the bottom left:
     - Summary: `Initial website upload`
     - Description: `Complete Mundra Asset website files`
   - Click **"Commit to main"**
   - Click **"Push origin"** (top right)
   
✅ **Done! Your files are now on GitHub!**

---

### Method B: Using Terminal/Command Line

1. Open Terminal (Mac) or Command Prompt (Windows)

2. Navigate to your website folder:
```bash
cd "/Users/charukant/Downloads/mundrasset /website"
```

3. Initialize Git:
```bash
git init
git add .
git commit -m "Initial commit: Mundra Asset website"
```

4. Connect to GitHub (replace YOUR-USERNAME):
```bash
git remote add origin https://github.com/YOUR-USERNAME/mundra-asset-website.git
git branch -M main
git push -u origin main
```

5. Enter your GitHub username and password when prompted

✅ **Done! Files uploaded!**

---

## Step 5: Deploy to Cloudflare Pages (FREE Hosting!)

1. **Go to Cloudflare Pages**
   - Visit: https://pages.cloudflare.com
   - Click "Sign up" (it's FREE!)
   - Or login if you have an account

2. **Create a New Project**
   - Click **"Create a project"**
   - Click **"Connect to Git"**
   - Select **"GitHub"**
   - Authorize Cloudflare to access your GitHub

3. **Select Your Repository**
   - Choose `mundra-asset-website`
   - Click **"Begin setup"**

4. **Configure Build Settings**
   - Project name: `mundra-asset` (or your choice)
   - Production branch: `main`
   - Build command: (leave blank)
   - Build output directory: `/` 
   - Click **"Save and Deploy"**

5. **Wait for Deployment** (usually takes 30-60 seconds)
   - You'll see a progress indicator
   - When done, you'll get a URL like: `mundra-asset.pages.dev`

✅ **Your website is LIVE!** 🎉

---

## Step 6: Add a Custom Domain (Optional)

1. In Cloudflare Pages, click your project
2. Go to **"Custom domains"**
3. Click **"Set up a custom domain"**
4. Enter your domain (e.g., `mundraasset.com`)
5. Follow the DNS setup instructions

---

## 🎯 Quick Recap

1. ✅ Created GitHub account
2. ✅ Created repository
3. ✅ Uploaded files (GitHub Desktop or Terminal)
4. ✅ Deployed to Cloudflare Pages
5. ✅ Got live URL: `your-site.pages.dev`

---

## 🔄 How to Update Your Website Later

### Using GitHub Desktop:
1. Edit files locally
2. Open GitHub Desktop
3. It will show changes
4. Add commit message
5. Click "Commit to main"
6. Click "Push origin"
7. Cloudflare auto-deploys in 30 seconds!

### Using Terminal:
```bash
cd "/Users/charukant/Downloads/mundrasset /website"
git add .
git commit -m "Updated homepage"
git push
```

---

## 📞 Need Help?

- GitHub Docs: https://docs.github.com
- Cloudflare Pages Docs: https://developers.cloudflare.com/pages
- Watch YouTube: "How to upload to GitHub" for visual guides

---

**You're all set! Your professional website will be live on the internet! 🚀**
