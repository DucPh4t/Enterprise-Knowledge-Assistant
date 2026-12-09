"""Admin and group HTTP contracts (§9.1, §10)."""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator, model_validator

Role = Literal["employee", "manager", "admin"]


def normalize_email(value: str) -> str:
    value = value.strip().lower()
    if len(value) > 254 or re.fullmatch(r"[^\s@]+@[^\s@]+", value) is None:
        raise ValueError("Email không hợp lệ.")
    return value


def _unique_groups(value: list[UUID]) -> list[UUID]:
    if len(value) != len(set(value)):
        raise ValueError("Các nhóm phải duy nhất.")
    return value


class AdminUserCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: str
    display_name: str = Field(
        min_length=1, max_length=100, validation_alias=AliasChoices("name", "display_name")
    )
    password: str = Field(min_length=12, max_length=128, repr=False)
    role: Role
    group_ids: list[UUID] = Field(default_factory=list)

    _email = field_validator("email")(normalize_email)
    _groups = field_validator("group_ids")(_unique_groups)

    @field_validator("display_name", mode="before")
    @classmethod
    def strip_name(cls, value: Any) -> Any:
        return value.strip() if isinstance(value, str) else value


class AdminUserPatchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: Role | None = None
    is_active: bool | None = None
    group_ids: list[UUID] | None = None

    @model_validator(mode="before")
    @classmethod
    def reject_null(cls, value: Any) -> Any:
        if isinstance(value, dict) and any(item is None for item in value.values()):
            raise ValueError("Không chấp nhận giá trị null.")
        return value

    @field_validator("group_ids")
    @classmethod
    def unique_groups(cls, value: list[UUID] | None) -> list[UUID] | None:
        return _unique_groups(value) if value is not None else None


class AdminGroupCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    slug: str
    name: str = Field(min_length=1, max_length=100)

    @field_validator("slug")
    @classmethod
    def normalize_slug(cls, value: str) -> str:
        value = value.strip().lower()
        if value == "all" or re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,63}", value) is None:
            raise ValueError("Slug nhóm không hợp lệ.")
        return value

    @field_validator("name", mode="before")
    @classmethod
    def strip_name(cls, value: Any) -> Any:
        return value.strip() if isinstance(value, str) else value


class DocumentACLRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    group_ids: list[UUID] = Field(min_length=1)
    _groups = field_validator("group_ids")(_unique_groups)


class GroupResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    slug: str
    name: str
    is_system: bool


class GroupListResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[GroupResponse]
    next_cursor: str | None = None


class AdminUserResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    email: str
    display_name: str
    role: Role
    is_active: bool
    group_ids: list[UUID]
    created_at: datetime


class AdminUserListResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[AdminUserResponse]
    next_cursor: str | None = None
