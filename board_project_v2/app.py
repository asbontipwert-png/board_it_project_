from flask import render_template, request, redirect, url_for
from board import app, db
from board.models import Ad, Category


@app.route('/')
def index():
    ads = Ad.query.order_by(Ad.id.desc()).all()
    return render_template('index.html', ads=ads)


@app.route('/ad/<int:ad_id>')
def ad_detail(ad_id):
    ad = Ad.query.get_or_404(ad_id)
    return render_template('ad_detail.html', ad=ad)


@app.route('/new', methods=['GET', 'POST'])
def new_ad():
    categories = Category.query.all()
    error = None

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        price = request.form.get('price', 0)
        cat_id = request.form.get('category_id')

        if not title or not description or not cat_id:
            error = 'Заполни все поля формы'
        else:
            item = Ad(
                title=title,
                description=description,
                price=int(price),
                category_id=int(cat_id)
            )
            db.session.add(item)
            db.session.commit()
            return redirect(url_for('index'))

    return render_template('new_ad.html', categories=categories, error=error)


@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)
