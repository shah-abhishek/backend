from neo4j import GraphDatabase

from app.config import (
    COGNODB_URI,
    COGNODB_USERNAME,
    COGNODB_PASSWORD,
)


driver = GraphDatabase.driver(
    COGNODB_URI,
    auth=(
        COGNODB_USERNAME,
        COGNODB_PASSWORD,
    ),
)


def run_query(query: str, parameters: dict | None = None):
    with driver.session() as session:
        result = session.run(
            query,
            parameters or {},
        )

        records = result.data()

        print("QUERY:", query)
        print("PARAMETERS:", parameters)
        print("RESULT:", records)

        return records

def get_developer_graph(developer_name: str):

    query = """
    MATCH path =
        (d:Developer {name: $developer_name})
        -[:HAS_SKILL|WORKS_AT*1..2]-
        (connected)

    RETURN path
    """

    nodes = {}
    relationships = {}

    with driver.session() as session:

        result = session.run(
            query,
            developer_name=developer_name,
        )

        for record in result:

            path = record["path"]

            # -------------------------
            # Nodes
            # -------------------------

            for node in path.nodes:

                node_id = str(node.element_id)

                labels = list(node.labels)

                if "Developer" in labels:
                    node_type = "Developer"

                elif "Skill" in labels:
                    node_type = "Skill"

                elif "Company" in labels:
                    node_type = "Company"

                else:
                    node_type = "Unknown"

                nodes[node_id] = {
                    "id": node_id,
                    "label": node.get("name"),
                    "type": node_type,
                }

            # -------------------------
            # Relationships
            # -------------------------

            for relationship in path.relationships:

                relationship_id = str(
                    relationship.element_id
                )

                relationships[relationship_id] = {
                    "id": relationship_id,
                    "source": str(
                        relationship.start_node.element_id
                    ),
                    "target": str(
                        relationship.end_node.element_id
                    ),
                    "type": relationship.type,
                }

    return {
        "nodes": list(nodes.values()),
        "links": list(relationships.values()),
    }