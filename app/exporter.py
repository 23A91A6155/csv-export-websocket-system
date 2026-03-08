import csv
from app.database import SessionLocal
from app.models import User


def export_users_to_csv(file_path="users_export.csv"):

    db = SessionLocal()

    users = db.query(User).all()

    with open(file_path, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(["id", "name", "email", "created_at"])

        for user in users:
            writer.writerow([
                user.id,
                user.name,
                user.email,
                user.created_at
            ])

    db.close()

    return file_path