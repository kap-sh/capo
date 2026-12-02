"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ViolationCode``."""

from typing import Literal, TypeAlias, cast

ViolationCode: TypeAlias = Literal[
    "APP_LIMIT",
    "ENVIRONMENT_LIMIT",
    "BACKEND_LIMIT",
    "BRANCH_LIMIT",
    "BRANCH_STORAGE_LIMIT",
    "DATABASE_MAX_CAPACITY_LIMIT",
    "DATABASE_BACKUP_RETENTION_LIMIT",
    "GRADUAL_DEPLOY",
    "VPC_BINDING",
    "OIDC",
]


# --- restJson1 ser/de ---
def serialize_json(value: ViolationCode) -> str:
    return value


def deserialize_json(data: str) -> ViolationCode:
    return cast(ViolationCode, data)
