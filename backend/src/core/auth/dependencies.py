from __future__ import annotations

from collections.abc import Callable

from fastapi import Depends, Header

from src.core.auth.models import CurrentUser, Role
from src.core.config import get_settings
from src.core.exceptions import AuthorizationError


def get_current_user(
    x_role: str | None = Header(default=None, alias="X-Role"),
    x_user: str | None = Header(default="scientist", alias="X-User"),
) -> CurrentUser:
    settings = get_settings()
    role_name = x_role or settings.default_role
    try:
        role = Role(role_name)
    except ValueError as exc:
        raise AuthorizationError(f"Unsupported role '{role_name}'.") from exc
    return CurrentUser(username=x_user or "scientist", role=role)


def require_roles(*roles: Role) -> Callable[[CurrentUser], None]:
    allowed = set(roles)

    def dependency(user: CurrentUser = Depends(get_current_user)) -> None:
        if user.role not in allowed:
            raise AuthorizationError()

    return dependency

