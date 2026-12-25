from app.database import Base
from app import model
from sqlalchemy.orm import configure_mappers
configure_mappers()
print("All model relationships configured successfully!")
print("Registered tables:")

for table_name in Base.metadata.tables:
    print(table_name)

print("\nTotal tables:", len(Base.metadata.tables))