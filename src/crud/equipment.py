from src.db.models import Equipment

def get_all_equipments(session, offset=0, pageSize=10):
    equipments = session.query(Equipment).order_by(Equipment.rarity.desc()).offset(offset).limit(pageSize).all()

    total = session.query(Equipment).count()

    return {"equipments": equipments, "total": total}