# 📤 How to Upload Your Project to GitHub

## Complete Step-by-Step Guide

---

## ✅ Step 1: Create a GitHub Account (If You Don't Have One)

1. Go to **https://github.com**
2. Click **Sign up**
3. Enter your email
4. Create a password
5. Choose username (e.g., `khalil-ayeb` or your name)
6. Verify your email
7. ✅ You now have a GitHub account!

---

## ✅ Step 2: Install Git (If Not Already Installed)

### For Windows:
1. Go to **https://git-scm.com/download/win**
2. Download the installer
3. Run the installer
4. Follow the setup (accept defaults)
5. Restart your computer

### Verify Git is installed:
```bash
git --version
```

You should see a version number like `git version 2.40.0`

---

## ✅ Step 3: Configure Git (First Time Setup)

Open PowerShell and run these commands:

```bash
git config --global user.name "Your Full Name"
git config --global user.email "your.email@example.com"
```

**Example:**
```bash
git config --global user.name "Khalil Ayeb"
git config --global user.email "khalil@example.com"
```

This tells Git who you are!

---

## ✅ Step 4: Create a GitHub Repository

### Online (in GitHub):

1. Go to **https://github.com** (logged in)
2. Click **+** icon (top right)
3. Click **New repository**
4. Fill in:
   - **Repository name**: `arabic-ner-project`
   - **Description**: "Arabic Named Entity Recognition with AraBERT"
   - **Public** (so others can see it)
   - ❌ Do NOT check "Initialize with README" (you already have one)
5. Click **Create repository**

✅ You now have an empty GitHub repository!

---

## ✅ Step 5: Initialize Git Locally

Go to your project folder and run:

```bash
cd "c:\Users\ayebk\OneDrive\Desktop\pfe project"
git init
```

This creates a `.git` folder (hidden) to track changes.

---

## ✅ Step 6: Configure Your Remote Repository

Copy this URL from GitHub (shown after you create repo):
```
https://github.com/YOUR-USERNAME/arabic-ner-project.git
```

Then run:
```bash
git remote add origin https://github.com/YOUR-USERNAME/arabic-ner-project.git
```

**Example** (replace with your actual URL):
```bash
git remote add origin https://github.com/khalil-ayeb/arabic-ner-project.git
```

---

## ✅ Step 7: Add Your Files to Git

Run this command in your project folder:

```bash
git add .
```

This stages ALL files for uploading.

**Check what will be uploaded:**
```bash
git status
```

You should see all your files listed in green with "new file:"

---

## ✅ Step 8: Create Your First Commit

```bash
git commit -m "Initial commit: Arabic NER project with improved notebooks and documentation"
```

This saves your files locally with a message.

---

## ✅ Step 9: Upload to GitHub

```bash
git branch -M main
git push -u origin main
```

**What this does:**
- Renames branch to `main`
- Uploads all files to GitHub

**Wait for it to complete...**

✅ When you see success message, your project is on GitHub!

---

## 🎉 Done! Verify on GitHub

1. Go to **https://github.com/YOUR-USERNAME/arabic-ner-project**
2. You should see all your files!
3. README.md will display automatically

---

## 📋 Quick Reference: All Commands in Order

```bash
# Step 1: Navigate to your project
cd "c:\Users\ayebk\OneDrive\Desktop\pfe project"

# Step 2: Initialize git
git init

# Step 3: Add remote (replace URL with yours)
git remote add origin https://github.com/YOUR-USERNAME/arabic-ner-project.git

# Step 4: Add files
git add .

# Step 5: Commit
git commit -m "Initial commit: Arabic NER project with improved notebooks and documentation"

# Step 6: Push to GitHub
git branch -M main
git push -u origin main
```

Copy and paste these commands one by one!

---

## 🔑 Important Points

### Your GitHub URL Format:
```
https://github.com/USERNAME/repository-name
```

### For Each Future Update:
```bash
git add .
git commit -m "Your message about changes"
git push
```

### Never Push Credentials:
- Keep API keys out of code
- Use `.gitignore` for sensitive files (covered next)

---

## 📝 Create .gitignore File (Optional But Recommended)

This tells Git which files NOT to upload.

Create a file named `.gitignore` in your project folder:

```
# Python
__pycache__/
*.pyc
*.pyo
*.egg-info/
dist/
build/

# Virtual Environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Model files (large, can be downloaded)
*.bin
checkpoint-*/
arabic_ner_model/

# Data splits (can be regenerated)
train.txt
valid.txt
test.txt
```

Then run:
```bash
git add .gitignore
git commit -m "Add .gitignore file"
git push
```

---

## ❓ Common Issues & Fixes

### Issue: "fatal: not a git repository"
**Fix**: Run `git init` in your project folder

### Issue: "Permission denied" or "fatal: could not read"
**Fix**: Check your GitHub URL is correct

### Issue: "Please tell me who you are"
**Fix**: Run the configuration commands from Step 3

### Issue: Large files error
**Fix**: Add them to `.gitignore` or delete them

---

## 🎓 What Just Happened

✅ Your project is now on GitHub!
✅ It's backed up in the cloud
✅ Others can see and use it
✅ You can access it from anywhere
✅ You can share the link with people

---

## 🚀 Next Steps After Uploading

### 1. Share Your Project
- Copy the GitHub URL
- Send to your advisor/team
- Share on LinkedIn

### 2. Add More Details to GitHub
- Edit the README on GitHub directly
- Add "Topics" tags
- Add a "License"

### 3. Continue Development
```bash
# Edit files locally
# Then:
git add .
git commit -m "Updated training script"
git push
```

### 4. Add a License (Optional)
1. On GitHub, click "Add file" → "Create new file"
2. Name it: `LICENSE`
3. GitHub will suggest licenses
4. Choose a license (MIT recommended)
5. Commit

---

## 📚 Learn More

- GitHub Docs: https://docs.github.com
- Git Tutorial: https://git-scm.com/book/en/v2
- Your Project URL: https://github.com/YOUR-USERNAME/arabic-ner-project

---

## ✅ Success Checklist

- [ ] Created GitHub account
- [ ] Installed Git
- [ ] Configured Git (name & email)
- [ ] Created GitHub repository
- [ ] Ran `git init` locally
- [ ] Added remote repository
- [ ] Ran `git add .`
- [ ] Ran `git commit -m "..."`
- [ ] Ran `git push`
- [ ] Verified files on GitHub.com
- [ ] Shared the link!

---

**That's it! Your project is now on GitHub!** 🎉

Need help? Ask me anything about these steps!
