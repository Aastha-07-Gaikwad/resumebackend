import re
def extract_skills(text):
    skills_list = [
        "python",
        "java",
        "c",
        "c++",
        "javascript",

        "html",
        "css",
        "bootstrap",
        "ajax",
        "xml",

        "react",
        "angular",
        "nodejs",
        "expressjs",

        "mysql",
        "mongodb",
        "oracle",
        "sql server",

        "spring",
        "springboot",
        "hibernate",
        "jdbc",
        "jsp",
        "servlet",
        "struts",

        "tensorflow",
        "machine learning",
        "deep learning",
        "nlp",

        "selenium",
        "jira",

        "php"
    ]

    text = text.lower()

    #Remove commas and special chars
    text =re.sub(r'[^a-zA-Z0-9+#]','',text)

    found_skills =[]

    for skill in skills_list:
        skill_lower = skill.lower()

        if skill_lower in text:
            found_skills.append(skill)

    return " ".join(found_skills)