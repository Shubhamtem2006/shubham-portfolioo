import json, urllib.request
from django.conf import settings
from django.contrib import messages
from django.db.models import F
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .models import *

def home(request):
    profile = Profile.objects.first()
    if profile and not request.session.get("counted"):
        Profile.objects.filter(pk=profile.pk).update(visitors=F("visitors") + 1)
        request.session["counted"] = True
        profile.refresh_from_db()
    skills, projects, certs = Skill.objects.all(), Project.objects.all(), Certificate.objects.all()
    return render(request, "portfolio/home.html", {
        "profile": profile, "skills": skills, "projects": projects, "certs": certs,
        "education": Education.objects.all(), "experience": Experience.objects.all(),
        "milestones": Milestone.objects.all(), "services": Service.objects.all(),
        "testimonials": Testimonial.objects.all(),
        "stats": {"projects": projects.count(), "skills": skills.count(),
                  "certs": certs.count(), "visitors": profile.visitors if profile else 0},
    })

@require_POST
def contact(request):
    name, email = request.POST.get("name", "").strip(), request.POST.get("email", "").strip()
    text = request.POST.get("message", "").strip()
    if name and email and text:
        ContactMessage.objects.create(name=name[:100], email=email[:254], message=text,
                                      phone=request.POST.get("phone", "")[:30])
        messages.success(request, "Thanks! Your message has been sent. I'll reply soon.")
    else:
        messages.error(request, "Please fill in your name, email and message.")
    return redirect("/#contact")

# ---------- Chat assistant ----------
def _context():
    p = Profile.objects.first()
    if not p:
        return None
    return {
        "p": p,
        "skills": ", ".join(f"{s.name} ({s.percent}%)" for s in Skill.objects.all()),
        "projects": [(x.title, x.description, x.live_url, x.github_url) for x in Project.objects.all()],
        "exp": [f"{e.role} at {e.company} ({e.period})" for e in Experience.objects.all()],
        "edu": [f"{e.degree}, {e.institute} ({e.years})" for e in Education.objects.all()],
        "services": ", ".join(s.title for s in Service.objects.all()),
        "certs": ", ".join(c.title for c in Certificate.objects.all()),
    }

def _fallback(msg, c):
    if not c:
        return "The portfolio profile hasn't been set up yet. Add one in Django Admin."
    p, q = c["p"], msg.lower()
    has = lambda *w: any(k in q for k in w)
    if has("hire", "work together", "available", "freelance", "rate"):
        return (f"You can hire {p.name} for {c['services']}. Email {p.email}"
                + (f", call {p.phone}" if p.phone else "") + ", or use the contact form below.")
    if has("contact", "email", "phone", "reach", "whatsapp", "linkedin", "github", "instagram"):
        links = [f"{n}: {u}" for n, u in (("LinkedIn", p.linkedin_url), ("WhatsApp", p.whatsapp_url),
                 ("Instagram", p.instagram_url), ("GitHub", p.github_url)) if u]
        return f"Email: {p.email}. Phone: {p.phone}. Location: {p.location}. " + " | ".join(links)
    if has("skill", "tech", "stack", "know", "language", "python", "react", "node"):
        return f"{p.name}'s skills: {c['skills']}."
    if has("project", "built", "portfolio", "work on"):
        if not c["projects"]: return "No projects have been added yet."
        return "Projects: " + " ".join(f"• {t}: {d}" for t, d, *_ in c["projects"][:4])
    if has("experience", "job", "career", "intern"):
        return "Experience: " + "; ".join(c["exp"]) if c["exp"] else "No experience entries yet."
    if has("educat", "study", "college", "degree", "university"):
        return "Education: " + "; ".join(c["edu"]) if c["edu"] else "No education entries yet."
    if has("certif"):
        return f"Certificates: {c['certs'] or 'none added yet'}."
    if has("service", "what do you do", "offer"):
        return f"Services: {c['services']}."
    if has("where", "location", "based", "live"):
        return f"{p.name} is based in {p.location}."
    return f"{p.name} is a {p.headline}. {p.bio} Ask me about skills, projects, experience, or how to hire him."

def _llm(history, c):
    p = c["p"]
    system = (f"You are the assistant on {p.name}'s portfolio site. Answer only from this data; "
              f"be concise and friendly. If unknown, suggest emailing {p.email}.\n"
              f"Headline: {p.headline}\nBio: {p.bio}\nSkills: {c['skills']}\n"
              f"Projects: {c['projects']}\nExperience: {c['exp']}\nEducation: {c['edu']}\n"
              f"Services: {c['services']}\nEmail: {p.email}\nPhone: {p.phone}\nLocation: {p.location}")
    body = json.dumps({"model": settings.OPENAI_MODEL, "max_tokens": 300,
                       "messages": [{"role": "system", "content": system}] + history}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions", body, {
        "Content-Type": "application/json", "Authorization": f"Bearer {settings.OPENAI_API_KEY}"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)["choices"][0]["message"]["content"].strip()

@require_POST
def chat_api(request):
    try:
        data = json.loads(request.body)
        message = str(data.get("message", "")).strip()[:500]
        history = [{"role": "assistant" if h.get("role") == "assistant" else "user",
                    "content": str(h.get("content", ""))[:500]} for h in data.get("history", [])[-8:]]
    except (ValueError, AttributeError):
        return JsonResponse({"error": "Invalid request"}, status=400)
    if not message:
        return JsonResponse({"error": "Empty message"}, status=400)
    c, reply = _context(), None
    if settings.OPENAI_API_KEY and c:
        try:
            reply = _llm(history + [{"role": "user", "content": message}], c)
        except Exception:
            reply = None  # fall back silently
    return JsonResponse({"reply": reply or _fallback(message, c)})
