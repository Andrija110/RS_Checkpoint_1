from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Kreiramo lokalnu SQLite bazu
DATABASE_URL = "sqlite:///./forum.db"

# check_same_thread=False je potrebno samo za SQLite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def init_database():    
    # Inicijalizacija tablica u bazi (automatski kreira forum.db)
    Base.metadata.create_all(bind=engine)

# Helper funkcija za dohvat baze (Dependency injection)
def get_database():
    db = SessionLocal()
    return db