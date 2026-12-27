import os
from werkzeug.security import generate_password_hash
from extensions import db
from models import Game, User


# Demo account and sample games, added when the database is empty
def seed_data():
    if not User.query.filter_by(email="demo@gamehub.local").first():
        db.session.add(User(username="demo", email="demo@gamehub.local",
                            password=generate_password_hash(os.getenv("DEMO_PASSWORD", "demo123"))))
        db.session.commit()

    if Game.query.count() == 0:
        data = [
            {"title": "genshin impact", "genre": "RPG", "rating": 4.8, "desc": "Explore a massive open world with elemental magic."},
            {"title": "minecraft", "genre": "Simulation", "rating": 4.9, "desc": "Build and survive in a blocky, procedurally generated world."},
            {"title": "pokemon legends arceus", "genre": "Adventure", "rating": 4.5, "desc": "Catch Pokemon in the ancient Hisui region."},
            {"title": "call of duty", "genre": "Shooter", "rating": 4.2, "desc": "Fast-paced military combat and multiplayer."},
            {"title": "gta v", "genre": "Action", "rating": 4.9, "desc": "Crime epic set in the sprawling city of Los Santos."},
            {"title": "palworld", "genre": "Simulation", "rating": 4.4, "desc": "Collect mysterious creatures and build bases."},
            {"title": "red dead redemption 2", "genre": "Action", "rating": 5.0, "desc": "An epic tale of life in the Wild West."},
            {"title": "hotwheels", "genre": "Racing", "rating": 4.1, "desc": "Fast toy car racing on gravity-defying tracks."},
            {"title": "forza horizon", "genre": "Racing", "rating": 4.7, "desc": "Open world driving and car culture festival."},
            {"title": "resident evil", "genre": "Action", "rating": 4.6, "desc": "Survive the horrors in a zombie-infested mansion."}
        ]

        for item in data:
            g = Game(
                title=item["title"],
                genre=item["genre"],
                description=item["desc"],
                rating=item["rating"],
                game_url="placeholder",
                images="placeholder",
                status="released"
            )
            db.session.add(g)
        
        db.session.commit()


if __name__ == "__main__":
    from app import app  # importing the app runs seed_data()
    print("Seed complete.")
