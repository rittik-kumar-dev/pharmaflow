from sqlalchemy import func
from app.database.session import SessionLocal
from app.models import Role
def seed_roles():
    db=SessionLocal()
    try:
        roles=["admin","staff"]
        for role_name in roles:
            existing_role=db.query(Role).filter(func.lower(Role.name)==role_name.lower()).first()
            if existing_role:
                print(f"{role_name} already exists")
                continue    
            new_role=Role(name=role_name)
            db.add(new_role)
        db.commit()    
        print("Role seeding is completed")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()    
if __name__=="__main__":
    seed_roles()
    