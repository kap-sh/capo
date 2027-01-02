"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RegistryRecordStatus``."""

from typing import Literal, TypeAlias, cast

RegistryRecordStatus: TypeAlias = Literal[
    "DRAFT",
    "PENDING_APPROVAL",
    "APPROVED",
    "REJECTED",
    "DEPRECATED",
    "CREATING",
    "UPDATING",
    "CREATE_FAILED",
    "UPDATE_FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordStatus) -> str:
    return value


def _deserialize_json(data: str) -> RegistryRecordStatus:
    return cast(RegistryRecordStatus, data)
