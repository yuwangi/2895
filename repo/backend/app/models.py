from datetime import datetime
from . import db

class Album(db.Model):
    __tablename__ = 'albums'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship: One album can have many photos
    photos = db.relationship('Photo', backref='album', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'photo_count': len(self.photos),
            'cover_url': self.photos[0].url if self.photos else None
        }

class Photo(db.Model):
    __tablename__ = 'photos'
    id = db.Column(db.Integer, primary_key=True)
    album_id = db.Column(db.Integer, db.ForeignKey('albums.id'), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    original_name = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def url(self):
        return f"/static/uploads/{self.filename}"

    def to_dict(self):
        return {
            'id': self.id,
            'album_id': self.album_id,
            'url': self.url,
            'original_name': self.original_name,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
