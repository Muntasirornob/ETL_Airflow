from sqlalchemy import create_engine
from config.settings import DATABASE_URL


def load_to_postgres(df, table_name: str):
    engine = create_engine(DATABASE_URL)

    df.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False,
        method="multi"
    )
    