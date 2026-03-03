import yaml
from sqlalchemy import create_engine, Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

# -----------------------
# Configuration Base de données
# -----------------------
DB_USER = "postgres"
DB_PASS = "postgres"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "compliancehub"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

# -----------------------
# Models
# -----------------------
class Framework(Base):
    __tablename__ = "framework"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    code = Column(String(100), nullable=False, unique=True)
    description = Column(Text)
    url = Column(String(300))
    requirements = relationship("Requirement", back_populates="framework")


class Requirement(Base):
    __tablename__ = "requirement"

    id = Column(Integer, primary_key=True)
    code = Column(String(100), nullable=False)
    description = Column(Text)
    framework_id = Column(Integer, ForeignKey("framework.id"))
    framework = relationship("Framework", back_populates="requirements")

# -----------------------
# Fonction import YAML hiérarchique
# -----------------------
def import_library_yaml(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    frameworks = data.get("frameworks", [])
    fw_inserted = 0
    req_inserted = 0

    for fw_item in frameworks:
        # Vérifier si le framework existe déjà
        fw = session.query(Framework).filter_by(code=fw_item["code"]).first()
        if not fw:
            fw = Framework(
                name=fw_item["name"],
                code=fw_item["code"],
                description=fw_item.get("description"),
                url=fw_item.get("url")
            )
            session.add(fw)
            session.commit()  # commit pour récupérer fw.id
            fw_inserted += 1

        # Insérer les requirements du framework
        for req_item in fw_item.get("requirements", []):
            # Vérifier si la requirement existe déjà
            req = session.query(Requirement).filter_by(code=req_item["code"]).first()
            if not req:
                req = Requirement(
                    code=req_item["code"],
                    description=req_item.get("description"),
                    framework_id=fw.id
                )
                session.add(req)
                req_inserted += 1

    session.commit()
    print(f"{fw_inserted} frameworks insérés avec succès.")
    print(f"{req_inserted} requirements insérés avec succès.")

# -----------------------
# Exécution
# -----------------------
if __name__ == "__main__":
    import_library_yaml("library.yml")