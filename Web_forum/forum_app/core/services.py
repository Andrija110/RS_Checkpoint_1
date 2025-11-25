from sqlalchemy.orm import Session
from forum_app.data.models import Post

# Funkcija za dohvat svih objava
def get_all_posts(db: Session):
    # Sortiramo silazno po ID-u (najnovije prvo)
    return db.query(Post).order_by(Post.id.desc()).all()

# Funkcija za kreiranje nove objave
def create_new_post(db: Session, title: str, content: str):
    new_post = Post(title=title, content=content)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post