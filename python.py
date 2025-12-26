import os
import shutil
from flask import Flask, request, jsonify, send_file, send_from_directory
import google.generativeai as genai

genai.configure(api_key="API")
model = genai.GenerativeModel("gemini-2.5-flash")

if not os.path.exists("generated"):
    os.makedirs("generated")
    

def extract_code(text, code_type):
    import re
    regex = None
    if code_type == "html":
        regex = re.compile(r"<html[\s\S]*<\/html>", re.I)
    elif code_type == "css":
        regex = re.compile(r"```(?:css)?([\s\S]*?)```", re.I)
    elif code_type == "js":
        regex = re.compile(r"```(?:javascript|js)?([\s\S]*?)```", re.I)

    match = regex.search(text) if regex else None
    if match:
        return match.group(1).strip() if match.lastindex else match.group(0).strip()

    if code_type == "css":
        return re.sub(r"</?style>", "", text, flags=re.I).strip()
    if code_type == "js":
        return re.sub(r"</?script>", "", text, flags=re.I).strip()

    return text.strip()

async def generate_file(prompt, code_type):
    response = model.generate_content(prompt)
    text = response.text
    return extract_code(text, code_type)

async def create_website(user_prompt):
    print("\n⏳ Generating professional website...")

    html_prompt = f"""Create only the FULL HTML5 page for: {user_prompt}.
     Requirements:
     - Must include Bootstrap 5 via CDN.
     - Must link to "style.css" and "script.js".
     - Use semantic sections: header, hero, main, footer. Write required information in detail for the website asked by user.
     - Do NOT include CSS or JS here.
     - Ensure proper spacing of the elements you put . 
     - If user asks for any clone replicate the exact frontend the website that has Ex: If user asks swiggy clone then add name restaurants, hotels, cusins and the same orange background . If whatsapp clone then chats, sample text of persons , status place, basically exactly same as the real whatsapp. if leetcode then also problem one side and solution to be done on other.
     - Ensure same color and design if asked for clone.
     - For clones do exact the same of websites.
     - Add atleast 5-10 cards for the websites always animated and gradient , attractive.
     - Don't be lazy to put many features. Add exact features user want.
     - Make it very attractive and don't just make sections, add all information also. Ex: If user asks for portfolio website then add good picture, name in big with animation and short description. Then add contact us with good box with name, email, phone number. FAQ section with 3-4 faqs, Experience in big cards, projects with image, name and description. Basically attractive with all needs.
     Respond ONLY with HTML code. Nothing else."""
    html = await generate_file(html_prompt, "html")
    with open(os.path.join("generated", "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("✅ index.html created in /generated")

    css_prompt = f"""Write only CSS code for styling the {user_prompt} website.
     Requirements:
     - Modern, professional theme ex: (blue + white shades).
     - Google Fonts (e.g., 'Poppins').
     - Smooth animations, hover effects, transitions.
     - Responsive design.
     - use good color combinations with gradients and make the cards more beautiful and professional. 
     - Mostly use center alignment but depending upon user choice change it.
     - Add atleast 5-10 cards for the websites always animated and gradient , attractive.
     - Add many glow, animations, hovers, slide, image for required website.
     - In cards use various animations like scale up/down, tilt effect, flip card animations, slide animations, fade, blur animations etc.
     - For text also animations like fade in/out, slide in text, typing effect, gradient text animations, letter spacing animations, wave/bounce text etc.
     - Don't keep plain solid colors, do good color combinations to ensure good user interface.
     - Always give name for website.
     - Ensure that important headings is highlited properly with necessary animations.
     - In background also try to add live animations or gradient background.
     - add images also.
     - Ensure proper spacing of the elements you put . 
     - For clones do exact same fonts, text, colors, background etc.
     - If user asks for any clone replicate the exact frontend the website that has Ex: If user asks swiggy clone then add name restaurants, hotels, cusins and the same orange background . If whatsapp clone then chats, and same interface. if leetcode then also problem one side and solution to be done on other.
     - Ensure same color and design if asked for clone.
     - Style should be very attractive , professional and user should feel wow.
     - Don't be lazy to put many features. Add exact features user want. Ex: if user ask for 10 cards then add 10 only..not less not more. If not mentioned any then add atleast 4 .
     Do NOT include <style> tags or any HTML/JS.
     Respond ONLY with CSS."""
    css = await generate_file(css_prompt, "css")
    with open(os.path.join("generated", "style.css"), "w", encoding="utf-8") as f:
        f.write(css)
    print("✅ style.css created in /generated")

    js_prompt = f"""Write only vanilla JavaScript for interactivity on the {user_prompt} website.
     Features:
     - Navbar toggle on mobile
     - Smooth scroll for anchor links
     - Button click ripple or highlight effect
     - add required animations effect and excellent interactions.
     Do NOT include <script> tags or any HTML/CSS.
     Respond ONLY with pure JavaScript."""
    js_code = await generate_file(js_prompt, "js")
    with open(os.path.join("generated", "script.js"), "w", encoding="utf-8") as f:
        f.write(js_code)
    print("✅ script.js created in /generated")

    print("\n🎉 Professional website generated successfully!")

app = Flask(__name__, static_folder="public", static_url_path="")

@app.route("/generate", methods=["POST"])
async def generate():
    data = request.json
    prompt = data.get("prompt", "")
    await create_website(prompt)

    return jsonify({
        "files": [
            {"name": "index.html", "url": "/generated/index.html"},
            {"name": "style.css", "url": "/generated/style.css"},
            {"name": "script.js", "url": "/generated/script.js"},
            {"name": "Download ZIP", "url": "/download"}
        ],
        "previewUrl": "/generated/index.html"
    })

@app.route("/download")
def download():
    shutil.make_archive("website", "zip", "generated")
    return send_file("website.zip", as_attachment=True)

@app.route("/")
def home():
    return send_from_directory("public", "index.html")

@app.route('/generated/<path:filename>')
def serve_generated(filename):
    return send_from_directory('generated', filename)

if __name__ == "__main__":
    app.run(port=5500, debug=True)