import os
 
dirs = [
    "data/raw/yellow/year=2023/month=01",
    "data/raw/yellow/year=2023/month=02",
    "data/raw/yellow/year=2023/month=03",
    "data/raw/lookup",
    "data/processed/yellow_clean",
    "data/warehouse",
    "scripts",
    "dbt/models/staging",
    "dbt/models/dims",
    "dbt/models/facts",
    "dbt/models/marts",
    "dbt/tests",
    "airflow/dags",
    "docker",
    "notebooks",
    "docs",
]
 
for d in dirs:
    os.makedirs(d, exist_ok=True)
    # Tạo file .gitkeep để Git theo dõi thư mục rỗng
    open(os.path.join(d, ".gitkeep"), "w").close()
 
print("Structure created!")
