"""Original structured script and metadata drafts; no LLM API required."""
import re
import hashlib


def _slug(text):
    value = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48]
    return value or hashlib.sha1(text.encode()).hexdigest()[:12]


def create_script(topic, language="English"):
    topic = topic.strip()
    if not topic:
        raise ValueError("Topic cannot be empty.")
    roman = language.lower() in {"roman urdu", "urdu roman", "roman-urdu"}
    if roman:
        sections = [
            ("Hook", f"Kya aap {topic} seekhna chahte hain, lekin samajh nahi aa raha kahan se shuru karein?"),
            ("Intro", "Is short mein hum is topic ko simple aur practical steps mein samjhenge."),
            ("Step 1", "Sab se pehle basics samjhein. Ek chhota beginner project choose karein aur khud practice karein."),
            ("Step 2", "Free tools se practice karein. Har roz ek chhota improvement karein aur apna kaam save karte rahein."),
            ("Step 3", "Apne best 3 samples ka portfolio banayein. Client ko wohi kaam dikhayein jo aap khud kar sakte hain."),
            ("Takeaway", "Kisi earning ya result ki guarantee nahi hoti. Skill, practice aur honest portfolio par focus karein."),
            ("Call to action", "Aisi practical skills videos ke liye channel subscribe karein."),
        ]
        description = f"{topic} ko beginner level par samjhein. Is video mein practical steps aur practice ideas share kiye gaye hain."
    else:
        sections = [
            ("Hook", f"Want to understand {topic}, but not sure where to start?"),
            ("Intro", "Here is a simple beginner-friendly way to approach it."),
            ("Step 1", "Learn the basics first. Choose one small beginner project and complete it yourself."),
            ("Step 2", "Practice with free tools. Improve one small thing each day and save your work."),
            ("Step 3", "Build a portfolio with your three strongest samples. Show clients only work you can genuinely deliver."),
            ("Takeaway", "No income or result is guaranteed. Focus on useful skills, consistent practice and an honest portfolio."),
            ("Call to action", "Subscribe for practical beginner-friendly skills tutorials."),
        ]
        description = f"A beginner-friendly introduction to {topic}, with practical steps and ideas for what to practice next. Verify factual claims before relying on them."
    narration = " ".join(body for _, body in sections)
    title = topic[:100]
    metadata = {"title": title, "description": description, "tags": ["skills", "beginners", "graphicdesign", "aitools", "learning"], "categoryId": "27", "language": language}
    markdown = f"# {title}\n\n**Language:** {language}\n\n"
    markdown += "\n\n".join(f"## {h}\n\n{b}" for h, b in sections)
    markdown += "\n\n## Before publishing\n\n- Verify factual claims.\n- Add a real demonstration or example.\n- Use only assets you own or are licensed to use.\n"
    return {"topic": topic, "slug": _slug(topic), "language": language, "sections": sections, "narration": narration, "markdown": markdown, "metadata": metadata}
