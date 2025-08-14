
from app import create_app
from app.models import db, User, Post, Category, Comment

app = create_app()
with app.app_context():
    # Usuario de ejemplo
    username = "matias_quiroga"
    email = "m.quiroga@itecriocuarto.org.ar"
    password = "matias123"
    if not User.query.filter_by(username=username).first():
        u = User(username=username, email=email)
        u.set_password(password)
        db.session.add(u)
    else:
        u = User.query.filter_by(username=username).first()

    # Categorías base
    base_cats = ["Flask", "MySQL", "Argentina", "Programación", "Proyectos"]
    cats = []
    for name in base_cats:
        c = Category.query.filter_by(name=name).first()
        if not c:
            c = Category(name=name)
            db.session.add(c)
        cats.append(c)

    db.session.commit()

    # Post de ejemplo
    if not Post.query.filter_by(title="Mi primera entrada con Flask").first():
        p1 = Post(title="Mi primera entrada con Flask",
                  content="Armé este miniblog para la EFI. Usé Flask + MySQL y migraciones. "
                          "La idea es simple pero funcional: usuarios, posts, comentarios y tags.",
                  author=u,
                  categories=cats[:3])
        db.session.add(p1)

    if not Post.query.filter_by(title="Checklist para entregar").first():
        p2 = Post(title="Checklist para entregar",
                  content="- Repo en GitHub
- Migraciones aplicadas
- .env configurado
- CRUD de posts y comentarios
- Context processor con categorías",
                  author=u,
                  categories=cats[3:])
        db.session.add(p2)

    db.session.commit()

    # Comentario de ejemplo
    p = Post.query.first()
    if p and not p.comments:
        c = Comment(content="Se ve bien! Falta pulir estilos pero funcional.", author=u, post=p)
        db.session.add(c)
        db.session.commit()

    print("Seed completado.")