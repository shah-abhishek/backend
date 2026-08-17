from fastapi import FastAPI

from app.database import (run_query, get_developer_graph,)
from app.queries.developer_queries import (
    get_all_developers,
    get_developer_skills,
    get_developers_by_skill,
    get_developers_with_shared_skills,
    find_developers_connected_to_company,
)
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def read_root():
    return {
        "message": "FastAPI is running"
    }


# -------------------------
# Developer
# -------------------------

@app.get("/developers")
async def developers():

    return get_all_developers()

@app.get("/developers/{name}/skills")
async def developer_skills(name: str):

    return get_developer_skills(name)

@app.get("/developers/shared-skills")
async def shared_skills():

    return get_developers_with_shared_skills()

@app.get("/developers/{developer_name}/graph")
async def developer_graph(developer_name: str):

    graph = get_developer_graph(developer_name)

    if not graph["nodes"]:
        raise HTTPException(
            status_code=404,
            detail="Developer not found",
        )

    return graph

@app.get("/developers/{developer_name}/connections")
async def developer_connections(developer_name: str):

    query = """
    MATCH (d:Developer)-[:HAS_SKILL]->(s:Skill)<-[:HAS_SKILL]-(other:Developer)

    WHERE d.name = $developer_name
      AND d <> other

    RETURN
        d.name AS developer,
        other.name AS connected_developer,
        collect(s.name) AS shared_skills
    """

    return run_query(
        query,
        {
            "developer_name": developer_name
        }
    )

@app.get("/developers/{developer_name}/network")
async def developer_network(developer_name: str):

    query = """
    MATCH
        (d:Developer)-[:HAS_SKILL]->(skill:Skill)
        <-[:HAS_SKILL]-(other:Developer)
        -[:WORKS_AT]->(company:Company)

    WHERE d.name = $developer_name
      AND d <> other

    RETURN
        d.name AS developer,
        other.name AS connected_developer,
        collect(DISTINCT skill.name) AS shared_skills,
        company.name AS company
    """

    return run_query(
        query,
        {
            "developer_name": developer_name
        }
    )

@app.get("/skills/{skill}/developers")
async def developers_by_skill(skill: str):

    return get_developers_by_skill(skill)

@app.get("/companies/{company}/network")
async def company_network(company: str):

    return find_developers_connected_to_company(company)


# -------------------------
# Skill
# -------------------------

@app.post("/skills")
async def create_skill():

    query = """
    MERGE (s:Skill {name: $name})

    RETURN s.name AS name
    """

    return run_query(
        query,
        {
            "name": "React",
        }
    )


# -------------------------
# Developer -> Skill
# -------------------------

@app.post("/developers/skill")
async def add_skill_to_developer():

    query = """
    MATCH (d:Developer {name: $developer_name})
    MATCH (s:Skill {name: $skill_name})

    MERGE (d)-[:HAS_SKILL]->(s)

    RETURN
        d.name AS developer,
        s.name AS skill
    """

    return run_query(
        query,
        {
            "developer_name": "Abhishek",
            "skill_name": "React",
        }
    )


# -------------------------
# Company
# -------------------------

@app.post("/companies")
async def create_company():

    query = """
    MERGE (c:Company {name: $name})

    RETURN c.name AS name
    """

    return run_query(
        query,
        {
            "name": "Wexa AI",
        }
    )


# -------------------------
# Developer -> Company
# -------------------------

@app.post("/developers/company")
async def assign_company():

    query = """
    MATCH (d:Developer {name: $developer_name})
    MATCH (c:Company {name: $company_name})

    MERGE (d)-[:WORKS_AT]->(c)

    RETURN
        d.name AS developer,
        c.name AS company
    """

    return run_query(
        query,
        {
            "developer_name": "Abhishek",
            "company_name": "Wexa AI",
        }
    )


# -------------------------
# Debug
# -------------------------

@app.get("/debug/developers")
async def debug_developers():

    query = """
    MATCH (d:Developer)
    RETURN d
    """

    return run_query(query)


@app.get("/debug/skills")
async def debug_skills():

    query = """
    MATCH (s:Skill)
    RETURN s
    """

    return run_query(query)


@app.get("/debug/skill-count")
async def skill_count():

    query = """
    MATCH (s:Skill)
    RETURN count(s) AS count
    """

    return run_query(query)


@app.get("/debug/database")
async def debug_database():

    query = """
    RETURN 1 AS connected
    """

    return run_query(query)


@app.get("/debug/relationships")
async def debug_relationships():

    query = """
    MATCH (d:Developer)-[r:HAS_SKILL]->(s:Skill)

    RETURN
        d.name AS developer,
        type(r) AS relationship,
        s.name AS skill
    """

    return run_query(query)


@app.delete("/debug/reset")
async def reset_database():

    query = """
    MATCH (n)
    DETACH DELETE n
    """

    return run_query(query)

