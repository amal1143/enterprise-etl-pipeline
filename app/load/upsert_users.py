import pandas as pd
from sqlalchemy import text
from app.load.database import engine


class UserUpsert:

    def upsert(self, csv_file):

        df = pd.read_csv(csv_file)

        with engine.begin() as conn:

            for _, row in df.iterrows():

                query = text("""
                INSERT INTO users (id, name, username, email, phone, website)
                VALUES (:id, :name, :username, :email, :phone, :website)

                ON CONFLICT (id)
                DO UPDATE SET

                    name = EXCLUDED.name,
                    username = EXCLUDED.username,
                    email = EXCLUDED.email,
                    phone = EXCLUDED.phone,
                    website = EXCLUDED.website;
                """)

                conn.execute(query, {
                    "id": int(row["id"]),
                    "name": row["name"],
                    "username": row["username"],
                    "email": row["email"],
                    "phone": row["phone"],
                    "website": row["website"]
                })

        print("✅ UPSERT completed successfully.")