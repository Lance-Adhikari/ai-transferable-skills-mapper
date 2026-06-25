import os
from datetime import datetime


def identify_skills(text):
    text = text.lower()

    transferable_skills = set()
    technical_skills = set()
    soft_skills = set()

    skill_keywords = {
        "communication": ["presented", "explained", "taught", "wrote", "talked", "shared"],
        "teamwork": ["team", "group", "classmate", "coworker", "partner", "collaborated"],
        "leadership": ["led", "managed", "organized", "guided", "helped others", "coached"],
        "problem-solving": ["solved", "fixed", "debugged", "improved", "challenge", "issue"],
        "organization": ["planned", "scheduled", "organized", "tracked", "managed"],
        "creativity": ["created", "designed", "made", "built", "edited", "content"],
        "research": ["researched", "studied", "analyzed", "learned", "investigated"],
        "adaptability": ["changed", "adjusted", "adapted", "learned", "new"],
    }

    technical_keywords = {
        "Python": ["python"],
        "GitHub": ["github", "git"],
        "HTML": ["html"],
        "CSS": ["css"],
        "JavaScript": ["javascript", "js"],
        "Flask": ["flask"],
        "Cloud Concepts": ["cloud", "google cloud", "aws", "azure"],
        "Cybersecurity": ["security", "cybersecurity", "authentication", "encryption"],
        "Data Analysis": ["data", "spreadsheet", "excel", "analysis"],
        "Video Editing": ["video", "youtube", "shorts", "editing"],
    }

    soft_keywords = {
        "Responsibility": ["responsible", "completed", "finished", "delivered"],
        "Confidence": ["presented", "interview", "explained", "shared"],
        "Attention to Detail": ["checked", "reviewed", "tested", "fixed"],
        "Time Management": ["deadline", "scheduled", "planned", "managed time"],
        "Collaboration": ["team", "group", "partner", "collaborated"],
    }

    for skill, keywords in skill_keywords.items():
        if any(keyword in text for keyword in keywords):
            transferable_skills.add(skill.title())

    for skill, keywords in technical_keywords.items():
        if any(keyword in text for keyword in keywords):
            technical_skills.add(skill)

    for skill, keywords in soft_keywords.items():
        if any(keyword in text for keyword in keywords):
            soft_skills.add(skill)

    if not transferable_skills:
        transferable_skills.add("Self-Reflection")
        transferable_skills.add("Learning Mindset")

    if not soft_skills:
        soft_skills.add("Adaptability")

    return {
        "transferable": sorted(transferable_skills),
        "technical": sorted(technical_skills),
        "soft": sorted(soft_skills)
    }


def generate_career_statement(skills, career_interest):
    transferable = ", ".join(skills["transferable"][:3])
    technical = ", ".join(skills["technical"][:3]) if skills["technical"] else "practical technology"

    return (
        f"I am an aspiring {career_interest} learner with strengths in "
        f"{transferable}. I use {technical} skills to solve problems, "
        f"learn new concepts, and turn experiences into useful career growth."
    )


def generate_resume_bullets(experience, tasks, skills):
    main_skills = skills["transferable"][:3]

    if not main_skills:
        main_skills = ["communication", "problem-solving", "organization"]

    bullets = [
        f"Applied {main_skills[0].lower()} skills through experience in {experience}.",
        f"Completed tasks such as {tasks}, demonstrating initiative and responsibility.",
        f"Developed transferable skills including {', '.join(main_skills).lower()} that can support future career opportunities."
    ]

    return bullets


def generate_job_keywords(skills, career_interest):
    keywords = set()

    keywords.add(career_interest.title())
    keywords.add("Entry Level")
    keywords.add("Internship")
    keywords.add("Resume")
    keywords.add("Interview Preparation")

    for skill in skills["transferable"]:
        keywords.add(skill)

    for skill in skills["technical"]:
        keywords.add(skill)

    for skill in skills["soft"]:
        keywords.add(skill)

    return sorted(keywords)


def save_summary_to_markdown(
    experience,
    tasks,
    tools,
    goal,
    career_interest,
    skills,
    career_statement,
    resume_bullets,
    job_keywords
):
    os.makedirs("outputs", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = f"outputs/transferable_skills_summary_{timestamp}.md"

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("# Transferable Skills Summary\n\n")

        file.write("## Experience\n")
        file.write(f"{experience}\n\n")

        file.write("## Tasks Completed\n")
        file.write(f"{tasks}\n\n")

        file.write("## Tools or Methods Used\n")
        file.write(f"{tools}\n\n")

        file.write("## Problem Solved or Lesson Learned\n")
        file.write(f"{goal}\n\n")

        file.write("## Career Interest\n")
        file.write(f"{career_interest}\n\n")

        file.write("## Transferable Skills\n")
        for skill in skills["transferable"]:
            file.write(f"- {skill}\n")

        file.write("\n## Technical Skills\n")
        for skill in skills["technical"]:
            file.write(f"- {skill}\n")

        file.write("\n## Soft Skills\n")
        for skill in skills["soft"]:
            file.write(f"- {skill}\n")

        file.write("\n## Career Identity Statement\n")
        file.write(f"{career_statement}\n\n")

        file.write("## Resume Bullet Ideas\n")
        for bullet in resume_bullets:
            file.write(f"- {bullet}\n")

        file.write("\n## Job Search Keywords\n")
        file.write(", ".join(job_keywords))

    return file_path