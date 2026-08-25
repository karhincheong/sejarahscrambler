from database import engine, Base
from model import Question

Base.metadata.create_all(bind=engine)
print("Database and tables created successfully.")
