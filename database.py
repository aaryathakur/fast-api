from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "sqlite:///./test.db"

#create_engine function is used to create a connection to the database specified by DATABASE_URL. In this case, it creates a connection to a SQLite database file named test.db located in the current directory.
engine = create_engine(DATABASE_URL)

#sessionmaker is a factory for creating new Session objects. sessionmaker ek factory ki tarah hai jo "Sessions" create karti hai. Ek session ka matlab hai—"Ek kaam ka session."
SessionLocal = sessionmaker(bind=engine)

#Ek parent class banao jisse saare Database Models (Tables) inherit karenge. Ye ek base class hai jisse hum apne database models ko define kar sakte hain. Iske bina aapko SQL queries khud likhni padti (CREATE TABLE...). Iske hone se aap sirf Python code likhte ho aur table apne aap ban jati hai.
#declarative_base (The Blueprint / Translator) -Isse ORM (Object-Relational Mapper) ka base. Ye Python classes ko SQL tables mein translate karta hai
Base = declarative_base()

# Component,         Role,                                                Analogy
# Engine,          Connection handle karna,                             Main Road/Bridge
# Session,Data    transactions handle karna (Add/Delete/Commit),         Bank Counter
# Base,         Python Class ko SQL Table mein map karna,                   Architect ka Blueprint
# Session ek temporary "Wait-list" hai, aur Commit wo "Final Button" hai jo data ko hamesha ke liye save karta hai.