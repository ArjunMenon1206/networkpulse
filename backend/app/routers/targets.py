from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.base import get_db
from app.models.target import Target
from app.schemas.target import TargetCreate, TargetOut, TargetUpdate
from app.services.auth_service import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/targets",
    tags=["Targets"]
)

@router.post("/", response_model=TargetOut)
def create_target(
    payload: TargetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    target = Target(
        url = payload.url,
        target_type = payload.target_type,
        interval = payload.interval,
        owner_id = current_user.id
    )

    db.add(target)
    db.commit()
    db.refresh(target)

    return target

@router.get('/', response_model = list[TargetOut])
def get_targets(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    targets = db.query(Target).filter(
        Target.owner_id == current_user.id
    ).all()

    return targets


@router.get('/{target_id}', response_model = TargetOut)
def get_target(
    target_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    target = db.query(Target).filter(
        Target.target_id == target_id,
        Target.owner_id == current_user.id
    ).first()

    if target is None:
        raise HTTPException(
            status_code = 404,
            detail = "Target not found!"
        )

    return target    

@router.delete("/{target_id}")
def delete_target(
    target_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    target = db.query(Target).filter(
        Target.target_id == target_id,
        Target.owner_id == current_user.id
    ).first()

    if target is None:
        raise HTTPException(
            status_code=404,
            detail="Target not found"
        )

    db.delete(target)
    db.commit()

    return {"message": "Target deleted successfully"}


@router.put("/{target_id}", response_model=TargetOut)
def update_target(
    target_id: int,
    payload: TargetUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)):

    target = db.query(Target).filter(
            Target.target_id == target_id,
            Target.owner_id == current_user.id
        ).first()

    if target is None:
        raise HTTPException(
            status_code=404,
            detail="Target not found"
        )

    target.url = payload.url
    target.interval = payload.interval
    target.target_type = payload.target_type

    db.commit()
    db.refresh(target)

    return target