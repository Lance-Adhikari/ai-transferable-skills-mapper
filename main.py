from skills_engine import (
    identify_skills,
    generate_career_statement,
    generate_resume_bullets,
    generate_job_keywords,
    save_summary_to_markdown
)


def main():
    print("=" * 60)
    print("AI Transferable Skills Mapper")
    print("=" * 60)
    print()
    print("This tool helps you turn your experiences into transferable skills,")
    print("resume bullets, job-search keywords, and a career identity statement.")
    print()

    experience = input("Describe an experience, project, job, volunteer work, or activity: ")
    tasks = input("What tasks did you complete? ")
    tools = input("What tools, technology, or methods did you use? ")
    goal = input("What problem did you solve or what did you learn? ")
    career_interest = input("What career area are you interested in? ")

    combined_text = f"{experience} {tasks} {tools} {goal} {career_interest}"

    skills = identify_skills(combined_text)
    career_statement = generate_career_statement(skills, career_interest)
    resume_bullets = generate_resume_bullets(experience, tasks, skills)
    job_keywords = generate_job_keywords(skills, career_interest)

    print()
    print("=" * 60)
    print("TRANSFERABLE SKILLS SUMMARY")
    print("=" * 60)

    print("\nTransferable Skills:")
    for skill in skills["transferable"]:
        print(f"- {skill}")

    print("\nTechnical Skills:")
    for skill in skills["technical"]:
        print(f"- {skill}")

    print("\nSoft Skills:")
    for skill in skills["soft"]:
        print(f"- {skill}")

    print("\nCareer Identity Statement:")
    print(career_statement)

    print("\nResume Bullet Ideas:")
    for bullet in resume_bullets:
        print(f"- {bullet}")

    print("\nJob Search Keywords:")
    print(", ".join(job_keywords))

    save_choice = input("\nDo you want to save this summary as a Markdown file? yes/no: ").lower()

    if save_choice == "yes":
        file_path = save_summary_to_markdown(
            experience,
            tasks,
            tools,
            goal,
            career_interest,
            skills,
            career_statement,
            resume_bullets,
            job_keywords
        )
        print(f"\nSummary saved successfully: {file_path}")

    print("\nThank you for using AI Transferable Skills Mapper!")


if __name__ == "__main__":
    main()