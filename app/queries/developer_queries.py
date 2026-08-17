from app.database import run_query


def get_all_developers():

    query = """
    MATCH (d:Developer)

    RETURN
        d.name AS name,
        d.experience AS experience

    ORDER BY d.name
    """

    return run_query(query)

def get_developer_skills(name: str):

    query = """
    MATCH (d:Developer {name: $name})
          -[:HAS_SKILL]->
          (s:Skill)

    RETURN
        d.name AS developer,
        collect(s.name) AS skills
    """

    return run_query(
        query,
        {
            "name": name,
        },
    )

def get_developers_by_skill(skill: str):

    query = """
    MATCH (d:Developer)
          -[:HAS_SKILL]->
          (s:Skill {name: $skill})

    RETURN
        d.name AS developer,
        d.experience AS experience

    ORDER BY d.experience DESC
    """

    return run_query(
        query,
        {
            "skill": skill,
        },
    ) 


def get_developers_with_shared_skills():

    query = """
    MATCH (d1:Developer)
          -[:HAS_SKILL]->
          (s:Skill)
          <-[:HAS_SKILL]-
          (d2:Developer)

    WHERE d1 <> d2

    RETURN
        d1.name AS developer,
        d2.name AS other_developer,
        collect(DISTINCT s.name) AS shared_skills
    """

    return run_query(query)
    

def find_developers_connected_to_company(company: str):

    query = """
    MATCH (candidate:Developer)
          -[:HAS_SKILL]->
          (skill:Skill)
          <-[:HAS_SKILL]-
          (employee:Developer)
          -[:WORKS_AT]->
          (company_node:Company {name: $company})

    WHERE candidate <> employee

    RETURN DISTINCT
        candidate.name AS developer,
        collect(DISTINCT skill.name) AS shared_skills,
        employee.name AS connected_employee,
        company_node.name AS company
    """

    return run_query(
        query,
        {
            "company": company,
        },
    )  