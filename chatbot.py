def improve_resume(resume_text):

    suggestions = []

    if "project" not in resume_text.lower():
        suggestions.append("Add a Projects section with technologies used.")

    if "skills" not in resume_text.lower():
        suggestions.append("Include a clear Skills section with programming languages.")

    if "experience" not in resume_text.lower():
        suggestions.append("Mention internships or practical experience.")

    if "achievement" not in resume_text.lower():
        suggestions.append("Add achievements or measurable results in your projects.")

    if len(suggestions) == 0:
        suggestions.append("Your resume looks good. Try adding quantified achievements.")

    return suggestions