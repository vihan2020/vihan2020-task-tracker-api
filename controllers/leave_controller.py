leaves = []


def create_leave(leave):
    new_leave = leave.model_dump()
    new_leave["status"] = "pending"

    leaves.append(new_leave)

    return new_leave


def get_leaves(leave_type=None):
    if leave_type:
        return [
            leave for leave in leaves
            if leave["leave_type"].lower() == leave_type.lower()
        ]

    return leaves


def get_leave(request_id):
    for leave in leaves:
        if leave["request_id"] == request_id:
            return leave

    return None


def update_status(request_id, status):
    for leave in leaves:
        if leave["request_id"] == request_id:
            leave["status"] = status
            return leave

    return None