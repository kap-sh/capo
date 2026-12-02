"""Generated from Smithy shape ``com.amazonaws.inspector2#IntegrationStatus``."""

from typing import Literal, TypeAlias, cast

IntegrationStatus: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "ACTIVE",
    "INACTIVE",
    "DISABLING",
    "ESTABLISHING_CONNECTION_IN_PROGRESS",
    "ESTABLISHING_CONNECTION_COMPLETED",
    "ESTABLISHING_CONNECTION_FAILED",
    "PENDING_MANIFEST_CODE",
    "DELETE_IN_PROGRESS",
    "DELETE_FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationStatus) -> str:
    return value


def deserialize_json(data: str) -> IntegrationStatus:
    return cast(IntegrationStatus, data)
