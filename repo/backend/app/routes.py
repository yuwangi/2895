import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, jsonify
from werkzeug.utils import secure_filename
from .models import Album, Photo, db

bp = Blueprint('routes', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp.route('/')
def index():
    albums = Album.query.order_by(Album.created_at.desc()).all()
    return render_template('index.html', albums=albums)

@bp.route('/album/new', methods=['POST'])
def create_album():
    name = request.form.get('name')
    description = request.form.get('description')
    
    if not name:
        flash('相册名称是必填项', 'error')
        return redirect(url_for('routes.index'))
    
    new_album = Album(name=name, description=description)
    db.session.add(new_album)
    db.session.commit()
    flash('相册创建成功', 'success')
    return redirect(url_for('routes.index'))

@bp.route('/album/<int:album_id>')
def album_detail(album_id):
    album = Album.query.get_or_404(album_id)
    return render_template('detail.html', album=album)

@bp.route('/album/<int:album_id>/delete', methods=['POST'])
def delete_album(album_id):
    album = Album.query.get_or_404(album_id)
    
    # Delete associated photo files
    for photo in album.photos:
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], photo.filename)
        if os.path.exists(file_path):
            os.remove(file_path)
    
    db.session.delete(album)
    db.session.commit()
    flash('相册及相关图片已删除', 'success')
    return redirect(url_for('routes.index'))

@bp.route('/album/<int:album_id>/upload', methods=['POST'])
def upload_photos(album_id):
    album = Album.query.get_or_404(album_id)
    
    if 'photos' not in request.files:
        flash('没有文件上传', 'error')
        return redirect(url_for('routes.album_detail', album_id=album_id))
    
    files = request.files.getlist('photos')
    
    if not files or files[0].filename == '':
        flash('请选择要上传的文件', 'error')
        return redirect(url_for('routes.album_detail', album_id=album_id))

    if len(files) > 5:
        flash('每次最多批量上传5张图片', 'error')
        return redirect(url_for('routes.album_detail', album_id=album_id))

    success_count = 0
    for file in files:
        if file and allowed_file(file.filename):
            # Check file size (5MB) - Werkzeug doesn't do this automatically during iter
            file.seek(0, os.SEEK_END)
            file_length = file.tell()
            file.seek(0)
            
            if file_length > 5 * 1024 * 1024:
                flash(f'文件 {file.filename} 超过5MB', 'error')
                continue

            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename))
            
            new_photo = Photo(
                album_id=album.id, 
                filename=unique_filename,
                original_name=file.filename
            )
            db.session.add(new_photo)
            success_count += 1
        else:
            flash(f'文件 {file.filename} 格式不支持', 'error')

    db.session.commit()
    if success_count > 0:
        flash(f'成功上传 {success_count} 张图片', 'success')
    
    return redirect(url_for('routes.album_detail', album_id=album_id))

@bp.route('/photo/<int:photo_id>/delete', methods=['POST'])
def delete_photo(photo_id):
    photo = Photo.query.get_or_404(photo_id)
    album_id = photo.album_id
    
    file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], photo.filename)
    if os.path.exists(file_path):
        os.remove(file_path)
    
    db.session.delete(photo)
    db.session.commit()
    flash('图片已删除', 'success')
    return redirect(url_for('routes.album_detail', album_id=album_id))
