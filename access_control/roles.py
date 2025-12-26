from system_log.event_logger import log_event

def is_admin(role: str) -> bool:
    """Checks if a user has the ADMIN role."""
    return role == "ADMIN"

def require_admin(username: str, role: str) -> bool:
    """
    Enforces admin privileges. Logs and denies access if the role is not ADMIN.
    """
    if role != "ADMIN":
        print("Access denied: Admin privileges required.")
        log_event(username, "UNAUTHORIZED_ACCESS", "DENIED")
        return False
    return True