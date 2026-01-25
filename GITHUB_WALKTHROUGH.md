# 🚀 GitHub Upload - STEP-BY-STEP WALKTHROUGH

**Time needed**: 10 minutes  
**Difficulty**: Easy  
**You'll need**: GitHub account, Git installed

---

## 🎯 What We're Doing

Taking your project from your computer and uploading it to GitHub so:
- ✅ It's backed up in the cloud
- ✅ Others can see your work
- ✅ You can access it from anywhere
- ✅ It looks professional for your resume/research

---

## 📋 Before You Start

### Do you have a GitHub account?
- **YES** → Skip to Step 3
- **NO** → Start at Step 1

### Do you have Git installed?
```bash
git --version
```
- **YES** (shows version) → Skip to Step 3
- **NO** (command not found) → Do Step 2

---

## ⏯️ STEP 1: Create GitHub Account (5 minutes)

### What to do:
1. Open browser
2. Go to **https://github.com**
3. Click **Sign up** (top right)

### Fill in:
- Email address
- Password
- Username (e.g., `khalil-ayeb`)

### Finish:
- Click **Create account**
- Verify your email
- ✅ Done!

---

## ⏯️ STEP 2: Install Git (5 minutes)

### On Windows:

1. Open browser
2. Go to **https://git-scm.com/download/win**
3. Click the .exe download link
4. Run the installer
5. Accept defaults, click **Next** all the way
6. Restart your computer

### Verify it worked:

Open PowerShell and type:
```bash
git --version
```

Should show: `git version 2.40.0` (or similar)

✅ Git is installed!

---

## ⏯️ STEP 3: Configure Git Locally (2 minutes)

Open PowerShell and run THESE EXACT COMMANDS:

```bash
git config --global user.name "Khalil Ayeb"
git config --global user.email "your.email@example.com"
```

Replace:
- `Khalil Ayeb` with your actual name
- `your.email@example.com` with your actual email

**Example:**
```bash
git config --global user.name "Khalil Ayeb"
git config --global user.email "khalil@outlook.com"
```

✅ Git knows who you are!

---

## ⏯️ STEP 4: Create GitHub Repository (3 minutes)

### In your browser (logged into GitHub):

1. Click **+** icon (top right of GitHub)
2. Click **New repository**
3. Fill in:

| Field | Value |
|-------|-------|
| Repository name | `arabic-ner-project` |
| Description | `Arabic Named Entity Recognition with AraBERT` |
| Public | ✓ (checked) |
| Initialize README | ✗ (unchecked - you have one) |

4. Click **Create repository**

### You'll see a screen with commands. COPY THIS URL:
```
https://github.com/YOUR-USERNAME/arabic-ner-project.git
```

**Example:**
```
https://github.com/khalil-ayeb/arabic-ner-project.git
```

✅ Repository is created!

---

## ⏯️ STEP 5: Upload Your Project (2 minutes)

Open PowerShell in your project folder:

```bash
cd "c:\Users\ayebk\OneDrive\Desktop\pfe project"
```

### Command 1: Initialize Git
```bash
git init
```

### Command 2: Add files
```bash
git add .
```

### Command 3: Make first commit
```bash
git commit -m "Initial commit: Arabic NER project with improved notebooks and documentation"
```

### Command 4: Set main branch
```bash
git branch -M main
```

### Command 5: Add remote (PASTE YOUR URL)
```bash
git remote add origin https://github.com/YOUR-USERNAME/arabic-ner-project.git
```

### Command 6: Push to GitHub
```bash
git push -u origin main
```

**Wait for it to finish...**

When you see:
```
✓ done
✓ complete
```

✅ Your project is on GitHub!

---

## 🎉 Verify It Worked

1. Open browser
2. Go to **https://github.com/YOUR-USERNAME/arabic-ner-project**
3. You should see:
   - All your files listed
   - README.md displayed nicely
   - Your commit message

**Success!** 🎊

---

## 📝 Copy-Paste All Commands

If you want to copy-paste (just replace the URL):

```bash
cd "c:\Users\ayebk\OneDrive\Desktop\pfe project"
git init
git add .
git commit -m "Initial commit: Arabic NER project with improved notebooks and documentation"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/arabic-ner-project.git
git push -u origin main
```

Just run these line by line!

---

## 🔄 After This: Update Your Project

**Whenever you make changes locally and want to upload:**

```bash
# Go to your project folder
cd "c:\Users\ayebk\OneDrive\Desktop\pfe project"

# Add changes
git add .

# Commit (write what you changed)
git commit -m "Updated training parameters"

# Push to GitHub
git push
```

**That's it! Same 3 commands every time.**

---

## ❓ Troubleshooting

### Error: "fatal: not a git repository"
- Run: `git init` first

### Error: "remote already exists"
- You already did step 5, just skip and do `git push`

### Error: "Permission denied" or "Authentication failed"
- Make sure URL is correct (copy from GitHub again)
- You may need to create a GitHub token (see below)

### GitHub asking for authentication:
1. Go to **https://github.com/settings/tokens**
2. Click **Generate new token**
3. Name it `git-token`
4. Check `repo` checkbox
5. Click **Generate token**
6. Copy the token
7. When Git asks for password, paste the token

---

## 🎓 What Happened

### git init
Creates a `.git` folder to track changes

### git add .
Stages all files to be uploaded

### git commit -m "..."
Saves files locally with a message

### git remote add origin URL
Tells Git where your GitHub repo is

### git push
Actually uploads files to GitHub

---

## 📱 Share Your Project

Once on GitHub, share the URL:
```
https://github.com/YOUR-USERNAME/arabic-ner-project
```

You can:
- Put it on your resume
- Share with your advisor
- Post on LinkedIn
- Show to employers
- Cite in research paper

---

## 🌟 Pro Tips

### 1. Update Frequently
```bash
git add .
git commit -m "Brief description of changes"
git push
```

### 2. Make Good Commit Messages
- ❌ "stuff" 
- ✅ "Fixed tokenization bug in data_utils.py"
- ❌ "update"
- ✅ "Improved inference pipeline with batch processing"

### 3. Keep Sensitive Data Out
Never push:
- Passwords
- API keys
- Personal information

### 4. Add a License
On GitHub, click "Add file" → "Create new file" → "LICENSE"  
Choose MIT License (recommended for research)

---

## 📊 After Everything

```
Your Computer              GitHub (Cloud)
    ↓                          ↓
project folder ←──git push── your repo
    ↓                          ↓
source code ←──git clone── available to all
```

Your code is now:
- ✅ Backed up
- ✅ Shareable
- ✅ Professional
- ✅ Accessible anywhere

---

## ✅ Quick Checklist

- [ ] GitHub account created
- [ ] Git installed
- [ ] Git configured (name & email)
- [ ] GitHub repo created
- [ ] `git init` ran locally
- [ ] `git add .` ran
- [ ] `git commit` ran
- [ ] `git remote add` ran
- [ ] `git push` ran
- [ ] Files visible on GitHub.com
- [ ] Shared the URL!

---

## 🎊 Congratulations!

Your project is now on GitHub! 

**Next time you make changes:**
```bash
git add .
git commit -m "What you changed"
git push
```

That's all you need! 🚀

---

**Questions?** Ask in the PowerShell output or check the full GITHUB_GUIDE.md!
