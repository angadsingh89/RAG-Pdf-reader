# 🚀 How to Deploy Your PDF Reader App

This guide will help you upload your code to GitHub and get a working link to share with others!

## Phase 1: Prepare Your Code (Already Started!)
I have already:
1. Created a `.gitignore` file (so we don't upload junk files).
2. Initialized a local Git repository.

## Phase 2: Configure Git (Required Once)
To save your changes, Git needs to know who you are. Run these two commands in your terminal (PowerShell), replacing the examples with your actual info:

```powershell
git config --global user.email "you@example.com"
git config --global user.name "Your Name"
```

## Phase 3: Save Your Code Locally
Once you've set your identity, save your files to the local repository:

```powershell
git add .
git commit -m "Initial commit of PDF Reader App"
```

## Phase 4: Create a GitHub Repository
1. Log in to [GitHub](https://github.com).
2. Click the **+** icon in the top-right corner and select **New repository**.
3. Name it `pdf-reader-app` (or whatever you like).
4. **Important**: Select **Public** (required for free Streamlit deployment).
5. Leave "Initialize this repository with..." options **unchecked** (we already have code).
6. Click **Create repository**.

## Phase 5: Connect and Push
Copy the commands GitHub shows you under the section **"…or push an existing repository from the command line"**. They will look like this:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/pdf-reader-app.git
git branch -M main
git push -u origin main
```
*Note: You may be asked to sign in to GitHub in a browser window.*

## Phase 6: Get Your Working Link (Streamlit Cloud)
This is the magic step to get a URL like `https://my-pdf-app.streamlit.app`!

1. Go to [share.streamlit.io](https://share.streamlit.io/).
2. Sign in with GitHub.
3. Click **New app** (or "Deploy").
4. Select "From existing repo".
5. Choose your repository: `YOUR_USERNAME/pdf-reader-app`.
6. Branch: `main`.
7. Main file path: `app.py`.
8. Click **Deploy!** 🎈

## Phase 7: Add Your API Key (Crucial!)
Your app needs the `Groq` API key to work online, just like it specifically asks for one in the code.

1. Once the app is deploying/deployed, click the **Settings** menu (three dots app options) on your deployed app.
2. Go to **Settings** > **Secrets**.
3. Add your key like this:
   ```toml
   GROQ_API_KEY = "gsk_..."
   ```
   *(Note: Since your app asks for the key in the sidebar, you might not strictly need this if users enter their own key. But if you want to provide a default one, you'd code it to read from `st.secrets`.)*

   **Current App Behavior**: Your `app.py` asks the user to input the key in the sidebar. This means you **don't** necessarily need to set secrets on Streamlit Cloud unless you change the code to use a default key. Users will just paste their own key to use your link!

---
**Done!** You now have a working link to share.
