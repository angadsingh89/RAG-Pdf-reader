# 📖 Complete Beginner's Guide to Running This App

## What This App Does (In Simple Terms)

Imagine you have a bunch of research papers (PDFs) and you want to ask questions about them. Instead of reading through hundreds of pages, this app:
1. **Reads** your PDF files
2. **Remembers** what's in them (stores them in a smart way)
3. **Answers** your questions by finding the relevant parts

It's like having a smart assistant that has read all your papers and can answer questions instantly!

---

## What You Need Before Starting

### 1. Python Installed
- Check if you have Python: Open PowerShell and type `python --version`
- If you see something like "Python 3.x.x", you're good!
- If not, download from: https://www.python.org/downloads/

### 2. A Groq API Key (FREE!)
- Go to: https://console.groq.com/
- Sign up for a free account (takes 2 minutes)
- Once logged in, go to "API Keys" section
- Click "Create API Key"
- **Copy and save this key** - you'll need it!

---

## Step-by-Step: How to Run the App

### Step 1: Open PowerShell/Terminal
1. Press `Windows Key + X`
2. Click "Windows PowerShell" or "Terminal"
3. Navigate to your project folder:
   ```powershell
   cd C:\Users\angad\OneDrive\Desktop\cursor
   ```

### Step 2: Install Required Packages
Type this command and press Enter:
```powershell
pip install -r requirements.txt
```
**What this does:** Downloads all the tools/libraries the app needs to work.

**Wait for it to finish** - it might take 2-5 minutes. You'll see lots of text scrolling. When you see your cursor back (no more text), it's done!

### Step 3: Run the App
Type this command and press Enter:
```powershell
streamlit run app.py
```

**What happens:**
- You'll see some text appear
- It should say something like "You can now view your Streamlit app in your browser"
- Your web browser should automatically open to a page that looks like a website

**If browser doesn't open automatically:**
- Look for a line that says: "Local URL: http://localhost:8501"
- Copy that URL and paste it into your browser

### Step 4: Using the App

#### A. Enter Your API Key
- On the left side of the page, you'll see a sidebar
- Find the box that says "🔑 Groq API Key"
- Paste your API key that you copied earlier
- The app will save it for this session

#### B. Upload PDF Files
- In the main area, you'll see "Step 1 — Upload PDF(s)"
- Click "Browse files" or drag and drop PDF files
- You can upload multiple PDFs at once
- Once uploaded, click the "Build Index" button
- **Wait** - this might take 1-2 minutes. You'll see progress messages.

#### C. Ask Questions
- Scroll down to "Step 2 — Ask Questions"
- Type a question in the text box (like "What is the main topic of this paper?")
- Click "Ask"
- Wait a few seconds...
- You'll get an answer with sources showing where the info came from!

---

## What Each Part of the Code Does

### The Main Components:

1. **PDF Reader (`extract_text_from_pdf_bytes`)**
   - Takes your PDF file
   - Extracts all the text from it
   - Like copying all text from a PDF and pasting it

2. **Text Splitter (`chunk_documents`)**
   - Takes the long text
   - Cuts it into smaller pieces (chunks)
   - Why? Because AI models work better with smaller pieces
   - Like cutting a long article into paragraphs

3. **Embeddings (`SentenceTransformerEmbeddings`)**
   - Converts text into numbers (vectors)
   - These numbers represent the "meaning" of the text
   - Similar meanings = similar numbers
   - This is how the app "understands" what your text is about

4. **Vector Database (`Chroma`)**
   - Stores all those number representations
   - Makes it super fast to search through them
   - Like a super-smart filing cabinet

5. **Question Answering (`RetrievalQA`)**
   - When you ask a question:
     - Finds the most relevant chunks (using those numbers)
     - Sends them + your question to the AI
     - Gets an answer back
   - Like a librarian finding the right book sections for your question

---

## Common Issues & Solutions

### Problem: "Module not found" error
**Solution:** Run `pip install -r requirements.txt` again

### Problem: "API key invalid" error
**Solution:** 
- Make sure you copied the entire API key
- Check for extra spaces
- Get a new key from Groq console

### Problem: "No text extracted" warning
**Solution:** 
- Your PDF might be scanned images (not real text)
- Try a different PDF that has selectable text
- Or use OCR software first

### Problem: App won't start
**Solution:**
- Make sure you're in the right folder (`cd` to the cursor folder)
- Check that `app.py` exists in that folder
- Try closing and reopening PowerShell

### Problem: Port already in use
**Solution:**
- Close any other Streamlit apps
- Or the app will automatically use port 8502, 8503, etc.

---

## What You'll See When It Works

1. **A nice web interface** with:
   - Title: "RAG Research Assistant"
   - Sidebar on the left with settings
   - Main area for uploading files and asking questions

2. **When you upload PDFs:**
   - File names appear
   - "Build Index" button becomes active
   - Progress messages appear

3. **When you ask questions:**
   - Answer appears in a nice formatted box
   - Sources listed below showing which PDF and which section

---

## Stopping the App

- Go back to your PowerShell window
- Press `Ctrl + C`
- Type `Y` and press Enter if asked
- The app will stop and your browser page will close

---

## Tips for Best Results

1. **Use text-based PDFs** (not scanned images)
2. **Ask specific questions** - "What is X?" works better than "Tell me everything"
3. **Start with one PDF** to test, then add more
4. **Be patient** - first run takes longer (downloading models)

---

## Need Help?

If something doesn't work:
1. Check the error message in PowerShell
2. Make sure all steps were followed
3. Try restarting (close everything and start over)

Good luck! 🚀
