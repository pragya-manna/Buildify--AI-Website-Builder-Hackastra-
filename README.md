# 🚀 Buildify – AI Website Builder

Buildify is an AI-powered web application that generates complete frontend websites from natural language prompts. Simply describe the website you want, and Buildify automatically creates professional **HTML, CSS, and JavaScript** files, provides a live preview, and allows you to download the generated project as a ZIP.

---

## ✨ Features

- 🤖 Generate websites using AI prompts
- 📄 Automatic HTML generation
- 🎨 Professional CSS with animations and responsive design
- ⚡ Interactive JavaScript generation
- 👀 Live website preview
- 📦 Download generated website as a ZIP
- 📱 Responsive and modern UI
- 🎯 Supports clone-style website generation (e.g., portfolio, restaurant, landing pages, etc.)

---

## 🛠️ Tech Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### AI
- Google Gemini 2.5 Flash API

---

## 📂 Project Structure

```
Buildify/
│── public/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
│── generated/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
│── python.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/pragya-manna/Buildify--AI-Website-Builder.git
```

### Move into the project

```bash
cd Buildify--AI-Website-Builder
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Replace the Gemini API key inside `app.py`:

```python
genai.configure(api_key="YOUR_API_KEY")
```

### Run the application

```bash
python python.py
```

Open:

```
http://localhost:5500
```

---

## 🚀 How It Works

1. Enter a website description.
2. The prompt is sent to the Flask backend.
3. Gemini AI generates:
   - `index.html`
   - `style.css`
   - `script.js`
4. Files are stored in the `generated/` folder.
5. Preview the generated website.
6. Download the complete project as a ZIP file.

---


## 🔮 Future Scope

- React and Next.js code generation
- Multi-page website support
- Drag-and-drop editing
- User authentication
- Project history
- One-click deployment

---

## 👩‍💻 Author

**Pragya Manna**
---

## 📜 License

This project is licensed under the MIT License.