import json
import yaml
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, StoredLibrary, LoadedLibrary, Framework, Requirement

# ----------------------------
# Engine & Session
# ----------------------------
engine = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5432/compliancehub"
)
Base.metadata.create_all(engine)  # tables automatic
Session = sessionmaker(bind=engine)
session = Session()

# ----------------------------
# Load JSON/YAML
# ----------------------------
def load_file(path):
    if path.endswith(".json"):
        with open(path) as f:
            return json.load(f)
    elif path.endswith((".yaml", ".yml")):
        with open(path) as f:
            return yaml.safe_load(f)
    else:
        raise Exception("Format non supporté")

# ----------------------------
# Populate Database
# ----------------------------
def populate_database(file_path):
    data = load_file(file_path)

    # Create Library
    lib = StoredLibrary(
        name=data["library"]["name"],
        description=data["library"]["description"]
    )
    session.add(lib)
    session.commit()

    # Create Version
    version = LoadedLibrary(
        version=data["version"]["number"],
        status=data["version"]["status"],
        library_id=lib.id
    )
    session.add(version)
    session.commit()

    # Insert Frameworks & Requirements
    for fw in data.get("frameworks", []):
        framework = Framework(
            name=fw["name"],
            code=fw["code"],
            description=fw["description"],
            url=fw["url"],
            library_id=lib.id
        )
        session.add(framework)
        session.commit()

        for req in fw.get("requirements", []):
            requirement = Requirement(
                code=req["code"],
                description=req["description"],
                framework_id=framework.id
            )
            session.add(requirement)

    session.commit()
    print("✅ Population terminée avec succès")

# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":
    populate_database("frameworks.yml")