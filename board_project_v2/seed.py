from board import app, db
from board.models import Category

cats = ['Электроника', 'Недвижимость', 'Транспорт', 'Одежда', 'Услуги']

with app.app_context():
    for c in cats:
        if not Category.query.filter_by(name=c).first():
            db.session.add(Category(name=c))
    db.session.commit()
    print('Готово')
