
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import current_user, login_required
from .models import db, Post, Comment, Category

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/')
def index():
    q = request.args.get('q','').strip()
    cat = request.args.get('cat','').strip()
    posts = Post.query.order_by(Post.created_at.desc())
    if q:
        posts = posts.filter(Post.title.ilike(f'%{q}%') | Post.content.ilike(f'%{q}%'))
    if cat:
        posts = posts.join(Post.categories).filter(Category.name==cat)
    posts = posts.all()
    return render_template('index.html', posts=posts, q=q, cat=cat)

@blog_bp.route('/post/<int:post_id>', methods=['GET', 'POST'])
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    if request.method == 'POST':
        if not current_user.is_authenticated:
            abort(403)
        content = request.form['content'].strip()
        if not content:
            flash('El comentario no puede estar vacío', 'warning')
        else:
            c = Comment(content=content, author=current_user, post=post)
            db.session.add(c)
            db.session.commit()
            flash('Comentario agregado', 'success')
        return redirect(url_for('blog.post_detail', post_id=post.id))
    return render_template('post_detail.html', post=post)

@blog_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_post():
    if request.method == 'POST':
        title = request.form['title'].strip()
        content = request.form['content'].strip()
        cat_names = [c.strip() for c in request.form.get('categories','').split(',') if c.strip()]
        if not title or not content:
            flash('Completa título y contenido', 'danger')
            return render_template('new_post.html')
        post = Post(title=title, content=content, author=current_user)
        # categories
        categories = []
        for name in cat_names:
            cat = Category.query.filter_by(name=name).first()
            if not cat:
                cat = Category(name=name)
                db.session.add(cat)
            categories.append(cat)
        post.categories = categories
        db.session.add(post)
        db.session.commit()
        flash('Post creado', 'success')
        return redirect(url_for('blog.post_detail', post_id=post.id))
    return render_template('new_post.html')

@blog_bp.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        abort(403)
    if request.method == 'POST':
        post.title = request.form['title'].strip()
        post.content = request.form['content'].strip()
        cat_names = [c.strip() for c in request.form.get('categories','').split(',') if c.strip()]
        categories = []
        for name in cat_names:
            cat = Category.query.filter_by(name=name).first()
            if not cat:
                cat = Category(name=name)
                db.session.add(cat)
            categories.append(cat)
        post.categories = categories
        db.session.commit()
        flash('Post actualizado', 'success')
        return redirect(url_for('blog.post_detail', post_id=post.id))
    cats = ', '.join([c.name for c in post.categories])
    return render_template('edit_post.html', post=post, cats=cats)

@blog_bp.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        abort(403)
    db.session.delete(post)
    db.session.commit()
    flash('Post eliminado', 'info')
    return redirect(url_for('blog.index'))

@blog_bp.route('/comment/<int:comment_id>/delete', methods=['POST'])
@login_required
def delete_comment(comment_id):
    c = Comment.query.get_or_404(comment_id)
    # Permitir borrar si eres el autor del comentario o del post
    if c.author != current_user and c.post.author != current_user:
        abort(403)
    db.session.delete(c)
    db.session.commit()
    flash('Comentario eliminado', 'info')
    return redirect(url_for('blog.post_detail', post_id=c.post_id))
