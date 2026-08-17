from app.database import run_query


def seed_developers():
    query = """
    MERGE (d:Developer {name: $name})
    SET d.experience = $experience

    RETURN d.name AS name
    """

    developers = [
        {
            "name": "Abhishek",
            "experience": 4,
        },
        {
            "name": "Rahul",
            "experience": 6,
        },
        {
            "name": "Priya",
            "experience": 3,
        },
        {
            "name": "Amit",
            "experience": 5,
        },
    ]

    for developer in developers:
        result = run_query(query, developer)
        print("Developer:", result)


def seed_skills():
    query = """
    MERGE (s:Skill {name: $name})

    RETURN s.name AS name
    """

    skills = [
        "React",
        "Python",
        "FastAPI",
        "TypeScript",
        "Node.js",
        "PostgreSQL",
        "Docker",
        "GraphQL",
    ]

    for skill in skills:
        result = run_query(
            query,
            {"name": skill},
        )

        print("Skill:", result)


def seed_companies():
    query = """
    MERGE (c:Company {name: $name})

    RETURN c.name AS name
    """

    companies = [
        "Wexa AI",
        "Google",
        "Microsoft",
        "Amazon",
    ]

    for company in companies:
        result = run_query(
            query,
            {"name": company},
        )

        print("Company:", result)


def seed_developer_skills():
    query = """
    MATCH (d:Developer {name: $developer_name})
    MATCH (s:Skill {name: $skill_name})

    MERGE (d)-[:HAS_SKILL]->(s)
    """

    relationships = [
        ("Abhishek", "React"),
        ("Abhishek", "TypeScript"),
        ("Abhishek", "Python"),
        ("Abhishek", "FastAPI"),

        ("Rahul", "React"),
        ("Rahul", "Node.js"),
        ("Rahul", "GraphQL"),

        ("Priya", "Python"),
        ("Priya", "FastAPI"),
        ("Priya", "PostgreSQL"),

        ("Amit", "React"),
        ("Amit", "Docker"),
        ("Amit", "PostgreSQL"),
    ]

    for developer_name, skill_name in relationships:

        run_query(
            query,
            {
                "developer_name": developer_name,
                "skill_name": skill_name,
            },
        )

        print(
            f"Skill relationship: "
            f"{developer_name} -> {skill_name}"
        )


def seed_developer_companies():
    query = """
    MATCH (d:Developer {name: $developer_name})
    MATCH (c:Company {name: $company_name})

    MERGE (d)-[:WORKS_AT]->(c)
    """

    relationships = [
        ("Abhishek", "Wexa AI"),
        ("Rahul", "Google"),
        ("Priya", "Microsoft"),
        ("Amit", "Amazon"),
    ]

    for developer_name, company_name in relationships:

        run_query(
            query,
            {
                "developer_name": developer_name,
                "company_name": company_name,
            },
        )

        print(
            f"Company relationship: "
            f"{developer_name} -> {company_name}"
        )


def main():
    print("🌱 Starting database seed...")

    seed_developers()
    seed_skills()
    seed_companies()

    seed_developer_skills()
    seed_developer_companies()

    print("✅ Database seed completed!")


if __name__ == "__main__":
    main()