"""Seed data minimal untuk CI: user, dataset, dan layer katalog Pekanbaru."""
from app.db.session import SessionLocal
from app.db.models.user import User, UserRole
from app.db.models.gis_dataset import GISDataset
from app.db.models.gis_layer import GISLayer
from app.services.semantic.catalog_presets import PEKANBARU_CATALOG
from app.services.semantic import semantic_service


def main() -> None:
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == "ci@scapegis.test").first()
        if user is None:
            user = User(email="ci@scapegis.test", name="CI", role=UserRole.ADMIN, is_active=True)
            db.add(user)
            db.commit()
            db.refresh(user)
        dataset = db.query(GISDataset).filter(GISDataset.name == "CI Pekanbaru").first()
        if dataset is None:
            dataset = GISDataset(user_id=user.id, name="CI Pekanbaru", original_filename="ci.geojson", file_type="geojson")
            db.add(dataset)
            db.commit()
            db.refresh(dataset)
        for entry in PEKANBARU_CATALOG:
            pattern = entry["name_pattern"]
            exists = db.query(GISLayer).filter(GISLayer.name == pattern).first()
            if exists is None:
                db.add(GISLayer(dataset_id=dataset.id, name=pattern))
        db.commit()
        print(semantic_service.seed_pekanbaru_semantics(db))
    finally:
        db.close()


if __name__ == "__main__":
    main()
