from fastapi import APIRouter, HTTPException
from models.leave_model import LeaveRequest
from controllers import leave_controller

router = APIRouter()


# POST - Create leave request
@router.post("/leaves")
def create_leave(leave: LeaveRequest):
    return leave_controller.create_leave(leave)


# GET - Display all leaves and filter by leave type
@router.get("/leaves")
def get_leaves(leave_type: str = None):
    return leave_controller.get_leaves(leave_type)


# GET - Display leave by request ID
@router.get("/leaves/{request_id}")
def get_leave(request_id: int):
    leave = leave_controller.get_leave(request_id)

    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    return leave


# PATCH - Update leave status
@router.patch("/leaves/{request_id}/status")
def update_status(request_id: int, status: str):
    if status.lower() not in ["approved", "rejected"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be approved or rejected"
        )

    leave = leave_controller.update_status(request_id, status.lower())

    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    return {
        "message": "Leave status updated successfully",
        "data": leave
    }