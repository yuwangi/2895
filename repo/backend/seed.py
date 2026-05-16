import os
import shutil
from app import create_app, db
from app.models import Album, Photo

def seed_data():
    app = create_app()
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        # Ensure upload folder is clean for seed
        upload_folder = app.config['UPLOAD_FOLDER']
        if os.path.exists(upload_folder):
            for filename in os.listdir(upload_folder):
                file_path = os.path.join(upload_folder, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)
                    elif os.path.is_dir(file_path):
                        shutil.rmtree(file_path)
                except Exception as e:
                    print(f'Failed to delete {file_path}. Reason: {e}')
        else:
            os.makedirs(upload_folder)

        # Create demo albums
        demo_albums = [
            Album(name="我的旅行", description="记录去过的大好河山与美景。"),
            Album(name="美食日记", description="吃货的自我修养，全在这里。"),
            Album(name="生活点滴", description="日常细碎的快乐，值得被收藏。")
        ]
        
        db.session.add_all(demo_albums)
        db.session.commit()

        # Create a dummy image for the first album
        dummy_image_content = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDAT\x08\xd7c\xf8\xff\xff?\x00\x05\xfe\x02\xfe\xdcG\xe1E\x00\x00\x00\x00IEND\xaeB`\x82'
        filename = "demo_photo.png"
        with open(os.path.join(upload_folder, filename), "wb") as f:
            f.write(dummy_image_content)
        
        photo = Photo(
            album_id=demo_albums[0].id,
            filename=filename,
            original_name="示例图片.png"
        )
        db.session.add(photo)
        db.session.commit()
        
        print("Demo data seeded successfully!")

if __name__ == '__main__':
    seed_data()
