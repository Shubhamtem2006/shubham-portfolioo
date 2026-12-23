from django.core.management.base import BaseCommand
from portfolio.models import *

class Command(BaseCommand):
    help = "Load sample portfolio content (edit everything later in Django Admin)."
    def handle(self, *a, **k):
        if Profile.objects.exists():
            self.stdout.write("Data already exists; skipping."); return
        Profile.objects.create(
            intro="I build fast, accessible web apps with React, Node.js and Python, from clean interfaces to reliable APIs.",
            bio="I'm a full stack developer who enjoys turning ideas into polished, working products. I care about readable code, responsive design and shipping things people actually use.",
            email="shubham@example.com", phone="+91 98765 43210", location="Bhopal, Madhya Pradesh, India",
            languages="English, Hindi, Marathi",
            linkedin_url="https://linkedin.com/in/your-handle", whatsapp_url="https://wa.me/919876543210",
            instagram_url="https://instagram.com/your-handle", github_url="https://github.com/your-handle")
        for i, (n, ic, pc) in enumerate([
            ("HTML", "fa-brands fa-html5", 95), ("CSS", "fa-brands fa-css3-alt", 90),
            ("JavaScript", "fa-brands fa-js", 88), ("ReactJS", "fa-brands fa-react", 85),
            ("Node.js", "fa-brands fa-node-js", 80), ("Express.js", "fa-solid fa-server", 78),
            ("Python", "fa-brands fa-python", 85), ("MySQL", "fa-solid fa-database", 75)]):
            Skill.objects.create(name=n, icon=ic, percent=pc, order=i)
        for i, (t, d, tech) in enumerate([
            ("Task Manager App", "Kanban-style task board with auth, drag and drop, and deadlines.", "React, Node.js, MySQL"),
            ("E-commerce Store", "Product catalog, cart and checkout flow with an admin dashboard.", "Django, JavaScript"),
            ("Weather Dashboard", "Live forecasts with charts and saved cities.", "React, REST API"),
            ("Blog Platform", "Markdown blog with comments and search.", "Express.js, MySQL")]):
            Project.objects.create(title=t, description=d, tech=tech, order=i,
                                   live_url="https://example.com", github_url="https://github.com/your-handle")
        Education.objects.create(degree="B.Tech in Computer Science", institute="Your University", years="2021 - 2025", details="Focus on web technologies and databases.", order=0)
        Education.objects.create(degree="Higher Secondary (12th)", institute="Your School", years="2019 - 2021", order=1)
        Experience.objects.create(role="Full Stack Developer Intern", company="Tech Company", period="2024 - Present", details="Built REST APIs and React dashboards used by internal teams.", order=0)
        Experience.objects.create(role="Freelance Web Developer", company="Self-employed", period="2023 - 2024", details="Delivered websites for small businesses.", order=1)
        for i, (y, t) in enumerate([("2019", "Started coding"), ("2021", "Began B.Tech"), ("2023", "First freelance client"), ("2024", "Joined as intern"), ("2025", "Graduated")]):
            Milestone.objects.create(year=y, title=t, order=i)
        for i, (t, s, y) in enumerate([("Python for Everybody", "Coursera", "2023"), ("Full Stack Web Development", "Udemy", "2023"), ("JavaScript Algorithms", "freeCodeCamp", "2022")]):
            Certificate.objects.create(title=t, issuer=s, year=y, order=i)
        for i, (t, d, ic) in enumerate([
            ("Web Development", "End-to-end websites and web apps.", "fa-solid fa-globe"),
            ("Website Design", "Clean, modern layouts that work on every screen.", "fa-solid fa-pen-ruler"),
            ("Frontend Development", "Fast React and vanilla JS interfaces.", "fa-solid fa-laptop-code"),
            ("Backend Development", "APIs, databases and authentication.", "fa-solid fa-server")]):
            Service.objects.create(title=t, description=d, icon=ic, order=i)
        for i, (n, r, f) in enumerate([
            ("Aarav Mehta", "Startup Founder", "Delivered on time and the code was clean. Communication was excellent."),
            ("Priya Sharma", "Product Manager", "Turned our rough idea into a polished product quickly."),
            ("Rohan Verma", "Team Lead", "Reliable, curious, and great at solving tricky bugs.")]):
            Testimonial.objects.create(name=n, role=r, feedback=f, rating=5 if i != 2 else 4, order=i)
        self.stdout.write(self.style.SUCCESS("Sample data loaded."))
