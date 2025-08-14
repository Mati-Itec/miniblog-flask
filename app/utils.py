
from .models import Category

def register_context_processors(app):
    @app.context_processor
    def inject_categories():
        # Listado de categorías para usar en navbar o filtros
        return {'all_categories': Category.query.order_by(Category.name.asc()).all()}
