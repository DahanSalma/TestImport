from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class StoredLibrary(Base):
    __tablename__ = "stored_library"
    id = Column(Integer, primary_key=True)
    name = Column(String(200))
    description = Column(Text)

class LoadedLibrary(Base):
    __tablename__ = "loaded_library"
    id = Column(Integer, primary_key=True)
    version = Column(String(50))
    status = Column(String(50))
    library_id = Column(Integer, ForeignKey("stored_library.id"))

class Framework(Base):
    __tablename__ = "framework"
    id = Column(Integer, primary_key=True)
    name = Column(String(200))
    code = Column(String(100))
    description = Column(Text)
    url = Column(String(300))
    library_id = Column(Integer, ForeignKey("stored_library.id"))

class Requirement(Base):
    __tablename__ = "requirement"
    id = Column(Integer, primary_key=True)
    code = Column(String(100))
    description = Column(Text)
    framework_id = Column(Integer, ForeignKey("framework.id"))